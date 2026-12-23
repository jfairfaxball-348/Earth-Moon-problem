"""Graph input, deterministic CNFs, and independent Earth–Moon evidence replay."""

from collections import deque
from hashlib import file_digest, sha256
from itertools import combinations
import json
import os
from pathlib import Path
import shutil
import subprocess
import time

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
    # On Windows a scanner can briefly hold a just-written file open, and the
    # replace then fails with access denied. Retry for a few seconds first.
    for delay in (0.05, 0.2, 0.5, 1.0, 2.0, 4.0, None):
        try:
            temporary.replace(path)
            return
        except PermissionError:
            if delay is None:
                raise
            time.sleep(delay)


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


CONTRACTION = "k9_contraction"


def _connected(vertices, edge_rows):
    """Whether the listed edges, all inside `vertices`, connect every vertex."""
    vertices = set(vertices)
    neighbors = {v: set() for v in vertices}
    for u, v in edge_rows:
        neighbors[u].add(v)
        neighbors[v].add(u)
    start = next(iter(vertices))
    seen, stack = {start}, [start]
    while stack:
        for u in neighbors[stack.pop()] - seen:
            seen.add(u)
            stack.append(u)
    return seen == vertices


def check_contraction(n, edges, row):
    """Validate a K9-contraction record and return its two edge sets.

    Record: a K8 `clique` Q of G, a `branch` set R disjoint from Q, a nonempty
    `core` R' inside R, and disjoint edge sets `first` (A) and `second` (B) of G.
    A connects R and joins every q in Q - N_G(R') to R; B connects R'.

    Lemma. No planar split puts A in one layer and B in the other. Otherwise
    contract R in A's layer; in B's layer delete R - R' and contract R'. Both
    layers stay planar. Each q in Q meets the merged vertex: through its A edge,
    or through a G-edge to R', which is in one layer or the other. The union
    then contains K9, whose thickness is three. Whole-layer Kuratowski cuts are
    the special case with B empty and a nonplanar A.
    """
    if (not isinstance(row, dict) or row.get("kind") != CONTRACTION
            or set(row) != {"kind", "clique", "branch", "core", "first", "second"}):
        raise ValueError("invalid contraction record")
    universe = set(edges)
    sets = {}
    for key in ("clique", "branch", "core"):
        value = row[key]
        if (not isinstance(value, list) or not value or len(set(value)) != len(value)
                or any(type(v) is not int or not 0 <= v < n for v in value)):
            raise ValueError(f"invalid contraction {key}")
        sets[key] = set(value)
    clique, branch, core = sets["clique"], sets["branch"], sets["core"]
    first, second = normalize_edges(row["first"], n), normalize_edges(row["second"], n)
    if (len(clique) != 8 or clique & branch or not core <= branch
            or not universe.issuperset(combinations(sorted(clique), 2))
            or not universe.issuperset(first) or not universe.issuperset(second)
            or set(first) & set(second)):
        raise ValueError("contraction record does not match the graph")
    inside = [e for e in first if branch.issuperset(e)]
    contacts = [e for e in first if not branch.issuperset(e)]
    if (any(len(set(e) & clique) != 1 or len(set(e) & branch) != 1 for e in contacts)
            or any(not core.issuperset(e) for e in second)
            or not _connected(branch, inside) or not _connected(core, second)):
        raise ValueError("contraction branch sets are not connected as recorded")
    neighbors = adjacency(n, edges)
    reached = {v for e in contacts for v in e if v in clique}
    if any(q not in reached and not neighbors[q] & core for q in clique):
        raise ValueError("contraction record misses a clique vertex")
    return first, second


MERGE = "k9_merge"


def check_merge(n, edges, row):
    """Validate a K9-merge record and return its two edge sets.

    Record: a K8 `clique` Q of G; `zones`, a list of pairs [Z, R] whose Z parts
    partition Q; a vertex set `other`, S; and disjoint edge sets `first` (A) and
    `second` (B) of G. The sets R and S avoid Q and may be empty. Every edge of G
    between two different Z parts is in B. A connects each R, and B connects S.
    Each q in Q, lying in Z with its R, has an A edge to R, a B edge to S, or a
    G edge to a vertex of both R and S.

    Lemma. No planar split puts A in one layer and B in the other. Otherwise
    contract S in B's layer. In A's layer keep the edges inside each Z, and those
    from each Z to its own R. Contract the R sets, joining any that overlap.
    This leaves separate planar pieces with one contracted vertex each, since the
    Z parts have no A-layer edge between them. Glue the pieces together at their
    contracted vertices: the result is planar, and no edge inside Q was lost.
    Name the merged vertex r in both layers. Each q meets r in one of them, so two
    planar graphs cover Q + r, a K9, whose thickness is three.
    """
    if (not isinstance(row, dict) or row.get("kind") != MERGE
            or set(row) != {"kind", "clique", "zones", "other", "first", "second"}):
        raise ValueError("invalid merge record")

    def labels(value):
        if (not isinstance(value, list) or len(set(value)) != len(value)
                or any(type(v) is not int or not 0 <= v < n for v in value)):
            raise ValueError("invalid merge vertex set")
        return set(value)

    universe = set(edges)
    clique, other = labels(row["clique"]), labels(row["other"])
    if not isinstance(row["zones"], list) or any(
            not isinstance(zone, list) or len(zone) != 2 for zone in row["zones"]):
        raise ValueError("invalid merge zones")
    zones = [(labels(part), labels(branch)) for part, branch in row["zones"]]
    first, second = normalize_edges(row["first"], n), normalize_edges(row["second"], n)
    if (len(clique) != 8 or not universe.issuperset(combinations(sorted(clique), 2))
            or sorted(v for part, _ in zones for v in part) != sorted(clique)
            or other & clique or any(branch & clique for _, branch in zones)
            or not universe.issuperset(first) or not universe.issuperset(second)
            or set(first) & set(second)):
        raise ValueError("merge record does not match the graph")
    for (one, _), (two, _) in combinations(zones, 2):
        if any(tuple(sorted((a, b))) not in second for a in one for b in two):
            raise ValueError("merge zones are not separated")
    for members, side in [*((branch, first) for _, branch in zones), (other, second)]:
        if members and not _connected(members, [e for e in side if members.issuperset(e)]):
            raise ValueError("merge branch set is not connected as recorded")
    neighbors, one, two = adjacency(n, edges), adjacency(n, first), adjacency(n, second)
    for part, branch in zones:
        for q in part:
            if not (one[q] & branch or two[q] & other or neighbors[q] & branch & other):
                raise ValueError("merge record misses a clique vertex")
    return first, second


CONTRACTIONS = {CONTRACTION: check_contraction, MERGE: check_merge}


def check_cut(n, edges, row):
    """Validate a contraction or merge record and return its two edge sets."""
    if not isinstance(row, dict) or row.get("kind") not in CONTRACTIONS:
        raise ValueError("unknown cut record")
    return CONTRACTIONS[row["kind"]](n, edges, row)


TWINS = "twin_order"


def common_neighbours(neighbors, u, v):
    """The shared neighbourhood of twins u and v, or None if they are not twins."""
    one, two = neighbors[u] - {v}, neighbors[v] - {u}
    return sorted(one) if one == two else None


def check_twin_order(n, edges, row):
    """Validate a twin-order row.

    Let u < v have the same neighbours apart from each other. Swapping twins, and
    swapping the two layers, are symmetries of the set of planar splits. So if
    there is a split, there is one whose list of layer bits, in edge order, is
    smallest among all its images. That split satisfies every row of this kind at
    once, and the unit clause on the first edge: read along the shared neighbours
    in label order, the layer bits of u's edges come no later than those of v's.
    """
    if (not isinstance(row, dict) or set(row) != {"kind", "vertices"} or row["kind"] != TWINS
            or not isinstance(row["vertices"], list) or len(row["vertices"]) != 2):
        raise ValueError("invalid twin order")
    u, v = row["vertices"]
    if type(u) is not int or type(v) is not int or not 0 <= u < v < n:
        raise ValueError("invalid twin order")
    if common_neighbours(adjacency(n, edges), u, v) is None:
        raise ValueError("twin order needs two twins")


FULL = "full_layers"
SEPARATOR = "tight_separator"
SEPARATOR_VERTICES = 6  # K6 has 1,296 spanning trees, K7 16,807.
NO_COUNTS = "no_edge_counts"


def check_full(n, edges, row):
    """Validate a full-layers row: at least four vertices S with 6|S| - 12 edges inside.

    Two planar layers have at most 3|S| - 6 edges each on S, so in a planar split
    both are triangulations of S. Every edge then lies on two faces of its own layer,
    with different third vertices, and every vertex of S has an edge in each layer.
    """
    if not isinstance(row, dict) or set(row) != {"kind", "vertices"} or row["kind"] != FULL:
        raise ValueError("invalid full-layers row")
    chosen = row["vertices"]
    if (not isinstance(chosen, list) or any(type(v) is not int or not 0 <= v < n for v in chosen)
            or chosen != sorted(set(chosen)) or len(chosen) < 4
            or sum(set(chosen).issuperset(e) for e in edges) != 6 * len(chosen) - 12):
        raise ValueError("full-layers row does not match the graph")


def check_separator(n, edges, row):
    """Validate a tight-separator row: S inside a full-layers set X, with G[X] - S disconnected.

    In a planar split both layers are triangulations of X (see check_full). Each has a cycle
    with all its vertices in S. Proof: let T be a layer, A one component of G[X] - S and B the
    rest of X - S. The vertices of a face of T are pairwise adjacent, so no face meets both A
    and B. Let F be the faces that meet A, and C the edges on exactly one face of F. F misses
    the faces at B, and any two faces are joined by a path of faces that share edges, so C is
    not empty. Every vertex is on an even number of edges of C, so C contains a cycle. An edge
    of C has no end in A, or both its faces would be in F, and none in B, or neither would.

    So G[S] contains two edge-disjoint cycles. In particular a tight biplanar graph has no
    separator of four or fewer vertices: two such cycles would use all six edges of K4, and
    a triangle of K4 leaves only a star.
    """
    if (not isinstance(row, dict) or set(row) != {"kind", "vertices", "within"}
            or row["kind"] != SEPARATOR):
        raise ValueError("invalid separator row")
    check_full(n, edges, {"kind": FULL, "vertices": row["within"]})
    board, within = row["vertices"], set(row["within"])
    if (not isinstance(board, list) or any(type(v) is not int for v in board)
            or board != sorted(set(board)) or not within.issuperset(board)
            or len(board) > SEPARATOR_VERTICES):
        raise ValueError("invalid separator row")
    rest = within.difference(board)
    if separated(adjacency(n, edges), rest) is None:
        raise ValueError("the board does not separate the full-layers set")


def separated(neighbors, rest):
    """The component of the least vertex of `rest` in G[rest], or None if that is all of it."""
    if not rest:
        return None
    seen, stack = {min(rest)}, [min(rest)]
    while stack:
        for u in neighbors[stack.pop()] & rest - seen:
            seen.add(u)
            stack.append(u)
    return None if seen == rest else seen


def coforests(inside):
    """The complement of every spanning forest: the edge sets that meet every cycle, minimally."""
    def joins(chosen):
        parent, count = {}, 0

        def root(v):
            while parent.setdefault(v, v) != v:
                v = parent[v]
            return v

        for u, v in chosen:
            u, v = root(u), root(v)
            if u != v:
                parent[u] = v
                count += 1
        return count

    rank = joins(inside)
    for forest in combinations(inside, rank):
        if joins(forest) == rank:
            yield [e for e in inside if e not in forest]


def cut_vertices(row):
    """The vertices a cut record speaks about."""
    if not isinstance(row, dict):
        return {v for e in row for v in e}
    if row["kind"] == MERGE:
        return {*row["clique"], *row["other"], *(v for _, branch in row["zones"] for v in branch)}
    return {*row["clique"], *row["branch"]}


def obstruction_sides(row):
    """Edge sets (A, B) that no planar split may place in opposite layers."""
    if isinstance(row, dict):
        return tuple(map(tuple, row["first"])), tuple(map(tuple, row["second"]))
    return tuple(row), ()


def validate_obstruction(n, edges, row, universe=None):
    """Return a normalized obstruction row after an independent structural check.

    A list is a Kuratowski subdivision inside G. A dict is a K9-contraction or K9-merge
    record, a twin order, a full-layers row, a tight separator, or a request to leave out
    the whole-graph edge counts, which only weakens the formula.
    """
    if isinstance(row, dict) and row.get("kind") == TWINS:
        check_twin_order(n, edges, row)
        return row
    if isinstance(row, dict) and row.get("kind") == FULL:
        check_full(n, edges, row)
        return row
    if isinstance(row, dict) and row.get("kind") == SEPARATOR:
        check_separator(n, edges, row)
        return row
    if row == {"kind": NO_COUNTS}:
        return row
    if isinstance(row, dict):
        first, second = check_cut(n, edges, row)
        return dict(row, first=[list(e) for e in first], second=[list(e) for e in second])
    import networkx as nx

    if __package__:
        from .biplanar_cegar import is_kuratowski_subdivision
    else:
        from biplanar_cegar import is_kuratowski_subdivision
    normalized = normalize_edges(row, n)
    try:
        valid = (universe or set(edges)).issuperset(normalized) and is_kuratowski_subdivision(normalized)
    except nx.NetworkXException as exc:
        raise ValueError("invalid Kuratowski obstruction") from exc
    if not valid:
        raise ValueError("invalid Kuratowski obstruction")
    return normalized


def partition_formula(n, edges, obstructions, supports=None):
    """The CNF whose models include a planar split, if there is one.

    A `supports` list is filled with one vertex set per clause, or None where the
    clause needs the whole graph. Any set of clauses whose supports lie in a
    vertex set S holds for some split of G[S], if G[S] has one.
    """
    from pysat.card import CardEnc, EncType

    def add(rows, support):
        clauses.extend(rows)
        if supports is not None:
            supports.extend([support] * len(rows))

    # A whole-layer swap can always ensure the first edge is in layer 2.
    positions = {edge: i for i, edge in enumerate(edges, 1)}
    clauses, n_vars = [], len(edges)
    if edges:
        add([[-1]], set())
    neighbors = adjacency(n, edges)
    counted = not any(isinstance(row, dict) and row["kind"] == NO_COUNTS for row in obstructions)
    for component in components(neighbors) if counted else ():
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
            add(count.clauses, None)
    for obstruction in obstructions:
        kind = obstruction["kind"] if isinstance(obstruction, dict) else None
        if kind == NO_COUNTS:
            continue
        if kind == FULL:
            chosen = set(obstruction["vertices"])
            inside, triangle, rows = [e for e in edges if chosen.issuperset(e)], {}, []
            for u, v in inside:
                for w in sorted(neighbors[u] & neighbors[v] & chosen):
                    if w > v:
                        # This variable may be true only if the triangle is in one layer.
                        n_vars += 1
                        triangle[u, v, w] = n_vars
                        one, two, three = positions[u, v], positions[u, w], positions[v, w]
                        rows += [[-n_vars, -one, two], [-n_vars, -two, three], [-n_vars, -three, one]]
            for u, v in inside:
                around = [triangle[tuple(sorted((u, v, w)))] for w in sorted(neighbors[u] & neighbors[v] & chosen)]
                # At least two triangles at each edge: leave out any one and another remains.
                rows += [around[:i] + around[i + 1:] for i in range(len(around))] or [[]]
            for v in sorted(chosen):
                at = [positions[tuple(sorted((u, v)))] for u in sorted(neighbors[v] & chosen)]
                rows += [at, [-x for x in at]]
            add(rows, chosen)
            continue
        if kind == SEPARATOR:
            # A layer has a cycle on the board unless some spanning forest of G[S] contains all
            # its edges there, so each layer has an edge outside every spanning forest.
            board = set(obstruction["vertices"])
            rows = []
            for rest in coforests([e for e in edges if board.issuperset(e)]):
                at = [positions[e] for e in rest]
                rows += [at, [-x for x in at]]
            add(rows, set(obstruction["within"]))
            continue
        if kind == TWINS:
            # `equal` means the two lists agree up to here. Then u's next bit is at most v's.
            u, v = obstruction["vertices"]
            equal = None
            for w in common_neighbours(neighbors, u, v):
                low, high = positions[tuple(sorted((u, w)))], positions[tuple(sorted((v, w)))]
                n_vars += 1
                given = [] if equal is None else [-equal]
                add([[*given, -low, high], [*given, high, n_vars], [*given, -low, n_vars]], {u, v, w})
                equal = n_vars
            continue
        # Variable true means layer 1. Forbid A in layer 1 with B in layer 2,
        # and the mirror. With B empty this is the original Kuratowski pair.
        first, second = obstruction_sides(obstruction)
        literals = [positions[edge] for edge in first] + [-positions[edge] for edge in second]
        add([literals, [-v for v in literals]], cut_vertices(obstruction) if supports is not None else None)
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


def checker_accepts(process, clauses):
    """Whether a drat-trim run verified the refutation of `clauses`.

    When the formula itself contains the empty clause, drat-trim prints "c trivial UNSAT" and
    "s VERIFIED" but exits with status 1. That run is accepted only if the regenerated formula does
    contain an empty clause, which refutes it outright.
    """
    lines = process.stdout.splitlines()
    if "s VERIFIED" not in lines:
        return False
    return process.returncode == 0 or ("c trivial UNSAT" in lines and any(not c for c in clauses))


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
    verified = checker_accepts(process, formula[1])
    return dict(result, status="VERIFIED" if verified else "REJECTED",
                checker_exit=process.returncode)


def check_embedding(n, edges, core_n, core_edges, mapping):
    """Check that `mapping` places the core inside the graph as a subgraph.

    Deleting edges and vertices keeps a planar split planar, so a graph that
    contains a nonbiplanar core is nonbiplanar.
    """
    if (not isinstance(mapping, list) or len(mapping) != core_n
            or any(type(v) is not int or not 0 <= v < n for v in mapping)
            or len(set(mapping)) != core_n):
        raise ValueError("invalid core vertex map")
    image = {tuple(sorted((mapping[a], mapping[b]))) for a, b in core_edges}
    if not set(edges).issuperset(image):
        raise ValueError("the core is not a subgraph of this graph")


def replay_core(directory, n, edges, checker, proof_seconds):
    """Replay the core named in core.json and check that this graph contains it."""
    record = read_json(directory / "core.json")
    if not isinstance(record, dict) or set(record) != {"attempt", "graph_sha256", "map"}:
        raise ValueError("invalid core record")
    home = (directory / record["attempt"]).resolve()
    if (home / "core.json").exists():
        raise ValueError("a core may not rest on another core")
    if digest(home / "graph.json") != record["graph_sha256"]:
        raise ValueError("the core graph has changed")
    core_n, core_edges, _ = read_graph(home / "graph.json")
    check_embedding(n, edges, core_n, core_edges, record["map"])
    return {"attempt": record["attempt"], "graph_sha256": record["graph_sha256"],
            "verdict": replay(home, checker, proof_seconds)["verdict"]}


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
        rows = read_json(directory / "obstructions.json")
        if not isinstance(rows, list):
            raise ValueError("expected a list of obstructions")
        universe = set(edges)
        obstructions = [validate_obstruction(n, edges, row, universe) for row in rows]
        result["obstruction_counts"] = {
            "kuratowski": sum(not isinstance(row, dict) for row in obstructions),
            **{kind: sum(isinstance(row, dict) and row["kind"] == kind for row in obstructions)
               for kind in (CONTRACTION, MERGE, TWINS, FULL, SEPARATOR)}}
        result["proofs"]["nonbiplanar"] = check_proof(
            directory, "nonbiplanar", partition_formula(n, edges, obstructions), checker, proof_seconds)

    if (directory / "core.json").is_file():
        result["core"] = replay_core(directory, n, edges, checker, proof_seconds)
    verified = {name for name, proof in result["proofs"].items() if proof["status"] == "VERIFIED"}
    colours = result.get("colours_used", 11)
    split = "layer_edge_counts" in result
    nonbiplanar = ("nonbiplanar" in verified or "density_obstruction" in result
                   or "clique9_obstruction" in result
                   or result.get("core", {}).get("verdict") == "NOT_BIPLANAR")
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
