"""Graph input, deterministic CNFs, and independent Earth–Moon evidence replay."""

from collections import deque
from hashlib import file_digest, sha256
from itertools import combinations
import json
import os
from pathlib import Path
import shutil
import subprocess

if __package__:
    from .check_rotation import check as check_rotation
else:
    from check_rotation import check as check_rotation


def read_json(path):
    def unique_keys(pairs):
        result = dict(pairs)
        if len(result) != len(pairs):
            raise ValueError("duplicate key in JSON")
        return result

    return json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_keys)


def write_json(path, data):
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8", newline="\n")
    temporary.replace(path)


def normalize_edges(raw, n=None):
    if not isinstance(raw, (list, tuple)):
        raise ValueError("expected a list of edges")
    edges = set()
    for pair in raw:
        if not isinstance(pair, (list, tuple)) or len(pair) != 2:
            raise ValueError(f"invalid edge {pair!r}")
        if any(type(v) is not int or v < 0 or (n is not None and v >= n) for v in pair):
            raise ValueError(f"edge endpoint out of range in {pair!r}")
        u, v = sorted(pair)
        if u == v or (u, v) in edges:
            raise ValueError(f"loop or duplicate edge {pair!r}")
        edges.add((u, v))
    return tuple(sorted(edges))


def read_graph(path):
    """Read repository graph JSON, a two-column edge list, or one graph6 record."""
    if path.suffix.lower() in {".g6", ".graph6"}:
        import networkx as nx

        try:
            graph = nx.from_graph6_bytes(path.read_bytes().strip())
        except nx.NetworkXException as exc:
            raise ValueError(f"invalid graph6 input: {exc}") from exc
        return len(graph), normalize_edges(list(graph.edges)), None
    if path.suffix.lower() != ".json":
        pairs = [line.partition("#")[0].split()
                 for line in path.read_text(encoding="utf-8-sig").splitlines()]
        edges = normalize_edges([list(map(int, pair)) for pair in pairs if pair])
        return max((v for _, v in edges), default=-1) + 1, edges, None

    data = read_json(path)
    if not isinstance(data, dict):
        raise ValueError("graph JSON must be an object")
    orders = [data[key] for key in ("num_vertices", "n") if key in data]
    if any(type(n) is not int or n < 0 for n in orders) or len(set(orders)) > 1:
        raise ValueError("invalid or inconsistent vertex count")
    n = orders[0] if orders else None
    edges = normalize_edges(data["edges"], n) if "edges" in data else None
    layers = None
    for first, second in (("edges_part1", "edges_part2"), ("E1", "E2")):
        if first not in data and second not in data:
            continue
        if first not in data or second not in data:
            raise ValueError("both edge lists are required for a supplied split")
        split = (normalize_edges(data[first], n), normalize_edges(data[second], n))
        union = normalize_edges(split[0] + split[1], n)
        if (edges is not None and edges != union) or (layers is not None and split != layers):
            raise ValueError("edge lists disagree with the supplied split")
        layers, edges = split, union
    if edges is None:
        raise ValueError("expected edges or two edge layers")
    return (max((v for _, v in edges), default=-1) + 1 if n is None else n), edges, layers


def adjacency(n, edges):
    neighbors = [set() for _ in range(n)]
    for u, v in edges:
        neighbors[u].add(v)
        neighbors[v].add(u)
    return neighbors


def components(neighbors):
    seen = set()
    for start in range(len(neighbors)):
        if start in seen:
            continue
        component, stack = [], [start]
        seen.add(start)
        while stack:
            v = stack.pop()
            component.append(v)
            new = neighbors[v] - seen
            seen.update(new)
            stack.extend(new)
        yield sorted(component)


def density_obstruction(n, edges):
    neighbors = adjacency(n, edges)
    for part in components(neighbors):
        m = sum(len(neighbors[v]) for v in part) // 2
        if len(part) >= 3 and m > 6 * len(part) - 12:
            return {"vertices": part, "edges": m, "two_layer_limit": 6 * len(part) - 12}
    return None


def peel(neighbors, k):
    """Removing vertices of degree < k preserves k-colourability in both directions."""
    degrees = [len(row) for row in neighbors]
    queue = deque(v for v, degree in enumerate(degrees) if degree < k)
    peeled = []
    while queue:
        v = queue.popleft()
        peeled.append(v)
        for u in sorted(neighbors[v]):
            degrees[u] -= 1
            if degrees[u] == k - 1:
                queue.append(u)
    return [v for v, degree in enumerate(degrees) if degree >= k], peeled


def colour_formula(n, edges, k):
    neighbors = adjacency(n, edges)
    core, peeled = peel(neighbors, k)
    order = {v: i for i, v in enumerate(core)}
    choices = {v: [i * k + c + 1 for c in range(k)] for v, i in order.items()}
    clauses = list(choices.values())
    clauses.extend([-a, -b] for row in choices.values() for a, b in combinations(row, 2))
    clauses.extend([-a, -b] for u, v in edges if u in choices and v in choices
                   for a, b in zip(choices[u], choices[v]))

    # Anchor an actual clique. Relabelling the k colours gives these units for
    # any proper k-colouring. Several deterministic starts keep the search cheap.
    core_set = set(core)
    ranked = sorted(core, key=lambda v: (-len(neighbors[v] & core_set), v))
    clique = []
    for first in ranked[:32]:
        found = [first]
        available = neighbors[first].copy()
        for v in ranked:
            if v in available:
                found.append(v)
                available.intersection_update(neighbors[v])
                if len(found) == k:
                    break
        if len(found) > len(clique):
            clique = found
        if len(clique) == k:
            break
    clauses.extend([choices[v][c]] for c, v in enumerate(clique))
    return len(core) * k, clauses, choices, peeled


def partition_formula(n, edges, obstructions):
    from pysat.card import CardEnc, EncType

    # A whole-layer swap can always ensure the first edge is in layer 2.
    positions = {edge: i for i, edge in enumerate(edges, 1)}
    clauses = [[-1]] if edges else []
    n_vars = len(edges)
    neighbors = adjacency(n, edges)
    for component in components(neighbors):
        # Use the support of each component, so isolated labels cannot
        # weaken the planar Euler bound in either layer.
        if len(component) < 3:
            continue
        bound = 3 * len(component) - 6
        literals = [positions[u, v] for u in component for v in sorted(neighbors[u]) if u < v]
        if len(literals) <= bound:
            continue
        for sign in (1, -1):
            count = CardEnc.atmost([sign * v for v in literals], bound=bound,
                                   top_id=n_vars, encoding=EncType.seqcounter)
            n_vars = count.nv
            clauses.extend(count.clauses)
    for obstruction in obstructions:
        literals = [positions[edge] for edge in obstruction]
        clauses.extend((literals, [-v for v in literals]))
    return n_vars, clauses


def dimacs_lines(n_vars, clauses):
    yield f"p cnf {n_vars} {len(clauses)}\n".encode("ascii")
    for row in clauses:
        yield (" ".join(map(str, [*row, 0])) + "\n").encode("ascii")


def digest(path):
    with path.open("rb") as handle:
        return file_digest(handle, "sha256").hexdigest()


def check_dimacs(path, n_vars, clauses):
    expected = sha256()
    for line in dimacs_lines(n_vars, clauses):
        expected.update(line)
    actual = digest(path)
    if actual != expected.hexdigest():
        raise ValueError(f"{path.name} does not match the CNF regenerated from the graph")
    return actual


def check_colouring(n, edges, colouring, limit):
    if (not isinstance(colouring, list) or len(colouring) != n
            or any(type(c) is not int or not 0 <= c < limit for c in colouring)
            or any(colouring[u] == colouring[v] for u, v in edges)):
        raise ValueError("invalid proper colouring")
    return len(set(colouring))


def check_split(n, edges, path):
    if not __debug__:
        raise RuntimeError("rotation verification requires Python without -O")
    order, union, parts = read_graph(path)
    if parts is None or (order, union) != (n, edges):
        raise ValueError("layers do not match the labelled graph")
    rotations = read_json(path).get("rotations")
    if not isinstance(rotations, list) or len(rotations) != 2:
        raise ValueError("expected a rotation system for each layer")
    for part, rotation in zip(parts, rotations):
        if not isinstance(rotation, dict) or set(rotation) != set(map(str, range(n))):
            raise ValueError("rotation keys do not match the labelled graph")
        neighbors = adjacency(n, part)
        for v, row in enumerate(neighbors):
            cyclic = rotation[str(v)]
            if (not isinstance(cyclic, list) or len(cyclic) != len(row)
                    or any(type(u) is not int for u in cyclic) or set(cyclic) != row):
                raise ValueError(f"invalid rotation at vertex {v}")
        for component in components(neighbors):
            if len(component) == 1:
                continue
            index = {v: i for i, v in enumerate(component)}
            local_edges = [(index[u], index[v])
                           for u in component for v in sorted(neighbors[u]) if u < v]
            local_rotation = {str(index[v]): [index[u] for u in rotation[str(v)]]
                              for v in component}
            try:
                check_rotation(len(component), local_edges, local_rotation)
            except AssertionError as exc:
                raise ValueError("a layer component failed the sphere rotation check") from exc
    return [len(part) for part in parts]


def find_checker(explicit):
    configured = explicit or os.environ.get("EARTH_MOON_DRAT_TRIM")
    if configured:
        command = shutil.which(str(configured))
        if not command:
            raise ValueError(f"DRAT checker not found: {configured}")
        return Path(command).resolve()
    local = Path(__file__).resolve().parents[1] / "artifacts/tmp/earth-moon-offline"
    for candidate in (local / "drat-trim.exe", local / "drat-trim", "drat-trim"):
        command = shutil.which(str(candidate))
        if command:
            return Path(command).resolve()
    return None


def check_proof(directory, name, formula, checker, seconds):
    cnf, proof = directory / f"{name}.cnf", directory / f"{name}.drat"
    result = {"cnf_sha256": check_dimacs(cnf, *formula)}
    if not proof.is_file():
        return dict(result, status="PROOF_NOT_EXPORTED")
    result["proof_sha256"] = digest(proof)
    if checker is None:
        return dict(result, status="CHECKER_MISSING")
    command = [str(checker), str(cnf.resolve()), str(proof.resolve()), "-I"]
    if seconds is None:
        # drat-trim compares elapsed time and its limit as signed C ints.
        # INT_MAX makes that timeout branch unreachable on the local build.
        command.extend(("-t", str(2**31 - 1)))
    try:
        process = subprocess.run(command,
                                 capture_output=True, text=True, errors="replace", timeout=seconds)
    except subprocess.TimeoutExpired:
        return dict(result, status="CHECKER_TIMEOUT")
    statuses = process.stdout.splitlines()
    if "s TIMEOUT" in statuses:
        return dict(result, status="CHECKER_TIMEOUT")
    verified = process.returncode == 0 and "s VERIFIED" in statuses
    return dict(result, status="VERIFIED" if verified else "REJECTED",
                checker_exit=process.returncode)


def replay(directory, checker, proof_seconds):
    """Derive the verdict from evidence files. Never consult result.json."""
    n, edges, _ = read_graph(directory / "graph.json")
    result = {"vertices": n, "edges": len(edges),
              "graph_sha256": digest(directory / "graph.json"), "proofs": {}}
    if checker is not None:
        result["checker_sha256"] = digest(checker)
    colouring, layers = directory / "coloring.json", directory / "layers.json"
    if colouring.is_file():
        result["colours_used"] = check_colouring(n, edges, read_json(colouring), 10)
    if layers.is_file():
        result["layer_edge_counts"] = check_split(n, edges, layers)
    if obstruction := density_obstruction(n, edges):
        result["density_obstruction"] = obstruction
    clique_path = directory / "clique9.json"
    if clique_path.is_file():
        # K9 has thickness three. A subgraph of a biplanar graph is biplanar.
        clique = read_json(clique_path)
        if (not isinstance(clique, list) or len(clique) != 9
                or any(type(v) is not int or not 0 <= v < n for v in clique)
                or len(set(clique)) != 9 or not set(edges).issuperset(combinations(sorted(clique), 2))):
            raise ValueError("invalid K9 obstruction")
        result["clique9_obstruction"] = clique
    for k in (9, 10):
        name = f"non{k}"
        if (directory / f"{name}.cnf").is_file():
            nv, clauses, _, _ = colour_formula(n, edges, k)
            result["proofs"][name] = check_proof(directory, name, (nv, clauses),
                                                 checker, proof_seconds)
    if (directory / "nonbiplanar.cnf").is_file():
        import networkx as nx

        if __package__:
            from .biplanar_cegar import is_kuratowski_subdivision
        else:
            from biplanar_cegar import is_kuratowski_subdivision
        obstructions = [normalize_edges(row, n) for row in read_json(directory / "obstructions.json")]
        universe = set(edges)
        try:
            valid = all(universe.issuperset(row) and is_kuratowski_subdivision(row)
                        for row in obstructions)
        except nx.NetworkXException as exc:
            raise ValueError("invalid Kuratowski obstruction") from exc
        if not valid:
            raise ValueError("invalid Kuratowski obstruction")
        result["proofs"]["nonbiplanar"] = check_proof(
            directory, "nonbiplanar", partition_formula(n, edges, obstructions), checker, proof_seconds)

    verified = {name for name, proof in result["proofs"].items() if proof["status"] == "VERIFIED"}
    colours = result.get("colours_used", 11)
    split = "layer_edge_counts" in result
    nonbiplanar = ("nonbiplanar" in verified or "density_obstruction" in result
                   or "clique9_obstruction" in result)
    if (split and nonbiplanar or colours <= 9 and "non9" in verified
            or colours <= 10 and "non10" in verified):
        raise ValueError("contradictory evidence")
    witness_path = directory / "witness.json"
    if witness_path.is_file():
        witness = read_json(witness_path)
        non9 = result["proofs"].get("non9", {})
        if (not isinstance(witness, dict) or not split or colours != 10
                or "proof_sha256" not in non9):
            raise ValueError("witness is missing its supporting evidence")
        metadata = witness.get("non9_evidence", {})
        expected = {**read_json(layers), "coloring": read_json(colouring),
                    "chromatic_number": 10, "graph_sha256": result["graph_sha256"]}
        if (not isinstance(metadata, dict) or
                any(json.dumps(witness.get(key), sort_keys=True) != json.dumps(value, sort_keys=True)
                for key, value in expected.items()) or
                any(metadata.get(key) != non9[key] for key in ("cnf_sha256", "proof_sha256"))):
            raise ValueError("witness differs from its supporting evidence")
    if nonbiplanar:
        verdict = "NOT_BIPLANAR"
    elif colours <= 9:
        verdict = "NINE_COLOURABLE"
    elif split and "non10" in verified:
        verdict = "BIPLANAR_AT_LEAST_ELEVEN"
    elif split and "non9" in verified:
        verdict = "EXACT_TEN_BIPLANAR" if colours == 10 else "BIPLANAR_AT_LEAST_TEN"
    else:
        verdict = "UNKNOWN"
    return dict(result, verdict=verdict)
