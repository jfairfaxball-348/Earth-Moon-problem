"""Search relabellings of a second planar page. Emit a replayable JSON receipt."""

import argparse
import hashlib
import json
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[2] / "tools"


def read_pages(data):
    n = data.get("n", data.get("num_vertices"))
    if type(n) is not int or n < 1:
        raise ValueError("expected a positive integer vertex count")
    keys = ("E1", "E2") if "E1" in data else ("edges_part1", "edges_part2")
    pages = []
    for key in keys:
        edges = set()
        for u, v in data[key]:
            if type(u) is not int or type(v) is not int or not (0 <= u < n and 0 <= v < n) or u == v:
                raise ValueError(f"invalid edge in {key}: {(u, v)}")
            edge = tuple(sorted((u, v)))
            if edge in edges:
                raise ValueError(f"duplicate edge in {key}: {edge}")
            edges.add(edge)
        pages.append(edges)
    return n, *pages


def page_digest(n, first, second):
    record = json.dumps([n, sorted(first), sorted(second)], separators=(",", ":"))
    return hashlib.sha256(record.encode("ascii")).hexdigest()


def validate_pages(n, first, second):
    # The existing independent rotation checker uses assertions.
    if not __debug__:
        raise RuntimeError("run the planarity checker with Python assertions enabled")
    sys.path.insert(0, str(TOOLS))
    from check_layers import certify_layer
    for page in (first, second):
        certify_layer(n, sorted(page))


def validate_groups(n, groups):
    labels = [v for block in groups for v in block]
    if any(type(v) is not int or not 0 <= v < n for v in labels):
        raise ValueError("group labels must be vertices")
    if any(len(block) < 2 for block in groups) or len(set(labels)) != len(labels):
        raise ValueError("groups must be disjoint and contain at least two distinct labels")


def possible_images(n, groups, prefix):
    """Images available to each source label after the specified choices."""
    images = [(v,) for v in range(n)]
    position = 0
    for block in groups:
        available = set(block)
        fixed = min(len(prefix) - position, len(block) - 1)
        for v in block[:fixed]:
            target = prefix[position]
            if type(target) is not int or target not in available:
                raise ValueError(f"invalid target {target} at prefix position {position}")
            images[v] = (target,)
            available.remove(target)
            position += 1
        choices = tuple(sorted(available))
        for v in block[fixed:]:
            images[v] = choices
    if position != len(prefix):
        raise ValueError("prefix extends beyond the specified groups")
    return images


def envelope(first, second, images):
    edges = first.copy()
    for u, v in second:
        edges.update(tuple(sorted((a, b))) for a in images[u] for b in images[v] if a != b)
    return edges


def fits(edges, palette):
    return all(palette[u] != palette[v] for u, v in edges)


def greedy_palette(n, edges, k):
    """Colour the k-core by saturation, then extend over every peeled vertex."""
    neighbours = [set() for _ in range(n)]
    for u, v in edges:
        neighbours[u].add(v)
        neighbours[v].add(u)
    core = set(range(n))
    degrees = list(map(len, neighbours))
    peel = [v for v in range(n) if degrees[v] < k]
    for v in peel:
        core.remove(v)
        for u in neighbours[v] & core:
            degrees[u] -= 1
            if degrees[u] == k - 1:
                peel.append(u)
    palette = [-1] * n
    used = [set() for _ in range(n)]
    while core:
        v = max(core, key=lambda u: (len(used[u]), degrees[u], -u))
        choice = next((c for c in range(k) if c not in used[v]), None)
        if choice is None:
            return None
        palette[v] = choice
        core.remove(v)
        for u in neighbours[v] & core:
            used[u].add(choice)
    for v in reversed(peel):
        forbidden = {palette[u] for u in neighbours[v]}
        palette[v] = next(c for c in range(k) if c not in forbidden)
    return tuple(palette)


def sat_leaf(n, edges, k, conflicts):
    from pysat.formula import CNF
    from pysat.solvers import Solver
    sys.path.insert(0, str(TOOLS))
    from s024_layer_first import color_cnf

    formula = CNF(from_string=color_cnf(n, edges, k))
    # Pin distinct colours on a literal clique. Any colouring can be renamed this way.
    graph = [set() for _ in range(n)]
    for u, v in edges:
        graph[u].add(v)
        graph[v].add(u)
    clique = []
    for v in sorted(range(n), key=lambda u: (-len(graph[u]), u)):
        if all(u in graph[v] for u in clique):
            formula.append([v * k + len(clique) + 1])
            clique.append(v)
            if len(clique) == k:
                break
    with Solver(name="g4", bootstrap_with=formula.clauses) as solver:
        solver.conf_budget(conflicts)
        answer = solver.solve_limited()
        if answer is not True:
            return None, "solver_unsat_unverified" if answer is False else "conflict_budget"
        model = {x for x in solver.get_model() if x > 0}
    return tuple(next(c for c in range(k) if v*k+c+1 in model) for v in range(n)), None


def search(data, groups, prefix=(), k=9, nodes=200, conflicts=0):
    n, first, second = read_pages(data)
    validate_groups(n, groups)
    if type(k) is not int or k < 1 or nodes < 0 or conflicts < 0:
        raise ValueError("expected a positive colour count and nonnegative budgets")
    possible_images(n, groups, prefix)
    validate_pages(n, first, second)
    pool = {}
    seeds = list(data.get("palettes", []))
    seeds.extend(data[key] for key in ("coloring", "colouring9") if key in data)
    for seed in seeds:
        if len(seed) != n or any(type(c) is not int for c in seed):
            raise ValueError("invalid seed palette")
        names = {c: i for i, c in enumerate(dict.fromkeys(seed))}
        palette = tuple(names[c] for c in seed)
        if len(names) <= k and fits(first, palette):
            pool[palette] = None

    order = [v for block in groups for v in block[:-1]]
    pending = [list(prefix)]
    covered, leads, saved = [], [], {}
    visits = 0
    while pending and visits < nodes:
        path = pending.pop()
        visits += 1
        images = possible_images(n, groups, path)
        edges = envelope(first, second, images)
        palette = next((p for p in pool if fits(edges, p)), None)
        if palette is None:
            palette = greedy_palette(n, edges, k)
        leaf = len(path) == len(order)
        reason = "greedy_miss"
        if palette is None and leaf and conflicts:
            palette, reason = sat_leaf(n, edges, k, conflicts)
        if palette is not None:
            if len(palette) != n or any(not 0 <= c < k for c in palette) or not fits(edges, palette):
                raise RuntimeError("improper palette returned by colour search")
            pool[palette] = None
            index = saved.setdefault(palette, len(saved))
            covered.append([path, index])
        elif leaf:
            leads.append(dict(prefix=path, reason=reason, n=n, E1=sorted(first), E2=sorted(edges-first)))
        else:
            pending.extend(path + [target] for target in reversed(images[order[len(path)]]))
    return dict(n=n, pages_sha256=page_digest(n, first, second), colours=k,
                groups=groups, prefix=list(prefix), visited=visits,
                palettes=list(saved), covered=covered, leads=leads, pending=pending[::-1])


def labels(value):
    return [int(part) for part in value.split(",") if part]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pages", type=Path)
    parser.add_argument("--group", type=labels, action="append", default=[], help="movable labels, e.g. 4,2,8")
    parser.add_argument("--prefix", type=labels, default=[], help="resume one target prefix from a receipt")
    parser.add_argument("--colours", type=int, default=9)
    parser.add_argument("--nodes", type=int, default=200)
    parser.add_argument("--sat-conflicts", type=int, default=0, help="optional PySAT budget per concrete leaf")
    args = parser.parse_args()
    result = search(json.loads(args.pages.read_text()), args.group, args.prefix,
                    args.colours, args.nodes, args.sat_conflicts)
    print(json.dumps(result))
