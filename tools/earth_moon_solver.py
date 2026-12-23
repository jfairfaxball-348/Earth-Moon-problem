#!/usr/bin/env python3
"""Offline exact-ten candidate checker for finite simple Earth–Moon graphs."""

import argparse
import ctypes
from itertools import islice
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time

if __package__:
    from . import earth_moon_certificate as evidence
    from . import earth_moon_frontier as frontier
    from . import earth_moon_planar as planarity
else:
    import earth_moon_certificate as evidence
    import earth_moon_frontier as frontier
    import earth_moon_planar as planarity


def flush_c_streams():
    # PySAT's Windows wheel writes a proof trace through a duplicate C FILE
    # handle. Flush it before Python closes the trace file: data left in the C
    # buffer is written to a closed handle at exit, and the C runtime then
    # fails the process with 0xC0000409, whatever Python's exit status.
    if os.name == "nt":
        ctypes.CDLL("ucrtbase").fflush(None)


def write_proof(directory, name, n_vars, clauses, solver):
    path = directory / f"{name}.cnf"
    temporary = path.with_suffix(".cnf.tmp")
    with temporary.open("wb") as handle:
        handle.writelines(evidence.dimacs_lines(n_vars, clauses))
    temporary.replace(path)

    flush_c_streams()  # The whole Glucose ASCII trace must be on disk before it is read.
    solver.prfile.seek(0)
    path = directory / f"{name}.drat"
    temporary = path.with_suffix(".drat.tmp")
    with temporary.open("wb") as handle:
        shutil.copyfileobj(solver.prfile, handle)
        if handle.tell() == 0:
            # Glucose can omit the trace for a root conflict. The checker
            # must still derive this explicit empty clause from the CNF.
            handle.write(b"0\n")
    temporary.replace(path)


def load_graph(nx, n, edges):
    graph = nx.empty_graph(n)
    graph.add_edges_from(edges)
    return graph


def colour(directory, n, edges, k):
    from pysat.solvers import Glucose4

    nv, clauses, choices, peeled = evidence.colour_formula(n, edges, k)
    chosen = {}
    if choices:
        with Glucose4(bootstrap_with=clauses, with_proof=True) as solver:
            if not solver.solve():
                write_proof(directory, f"non{k}", nv, clauses, solver)
                return None
            model = solver.get_model()
            flush_c_streams()  # The trace of a SAT answer is discarded, but must not stay buffered.
        model = {literal for literal in model if literal > 0}
        chosen = {v: next(c for c, var in enumerate(row) if var in model)
                  for v, row in choices.items()}
    neighbors = evidence.adjacency(n, edges)
    for v in reversed(peeled):
        blocked = {chosen[u] for u in neighbors[v] if u in chosen}
        chosen[v] = next(c for c in range(k) if c not in blocked)
    result = [chosen[v] for v in range(n)]
    evidence.check_colouring(n, edges, result, k)
    return result


def save_layers(directory, n, parts, embeddings):
    rotations = [{str(v): list(embedding.neighbors_cw_order(v)) for v in range(n)}
                 for embedding in embeddings]
    path = directory / "layers.json"
    evidence.write_json(path, {"num_vertices": n, "edges_part1": sorted(parts[0]),
                              "edges_part2": sorted(parts[1]), "rotations": rotations})


def try_layers(nx, directory, n, parts):
    checked = [nx.check_planarity(load_graph(nx, n, edges)) for edges in parts]
    if all(planar for planar, _ in checked):
        save_layers(directory, n, parts, [embedding for _, embedding in checked])
        return True
    return False


def greedy_split(nx, n, edges, seed):
    seed = seed or ((), ())
    layers = [load_graph(nx, n, part) for part in seed]
    assigned = set(seed[0]) | set(seed[1])
    degrees = [len(row) for row in evidence.adjacency(n, edges)]
    missing = (edge for edge in edges if edge not in assigned)
    for u, v in sorted(missing, key=lambda e: -(degrees[e[0]] + degrees[e[1]])):
        for layer in sorted(layers, key=lambda g: g.number_of_edges()):
            layer.add_edge(u, v)
            if nx.check_planarity(layer)[0]:
                break
            layer.remove_edge(u, v)
    return tuple(evidence.normalize_edges(list(layer.edges)) for layer in layers)


ENGINE = "k9-merge-v2"
CUT_LOG = "cuts-v2.jsonl"  # Version 1 logs hold many long cuts and only slow this engine down.
KURATOWSKI_TRIES, KURATOWSKI_CUTS = 8, 2
ANNEAL_MAX_VERTICES = 400
ANNEAL_MAX_SECONDS = 900
ANNEAL_AFTER_SECONDS = 15  # Many graphs are refuted sooner than this.


def edge(u, v):
    return (u, v) if u < v else (v, u)


def clique_scan(nx, n, edges):
    """Return a literal K9 if one is found, and the K8 subgraphs of the graph."""
    core = nx.k_core(load_graph(nx, n, edges), k=7)
    cliques = []
    for clique in islice(nx.find_cliques(core), 200000):
        if len(clique) >= 9:
            return sorted(clique[:9]), []
        if len(clique) == 8:
            # Without a K9 every K8 is a maximal clique, so this list is complete.
            cliques.append(tuple(sorted(clique)))
    return None, sorted(cliques)


def twin_rows(n, neighbors):
    """Twin orders for consecutive members of every class of twins (see check_twin_order)."""
    rows, done = [], set()
    for same in (lambda v: frozenset(neighbors[v] | {v}), lambda v: frozenset(neighbors[v])):
        classes = {}
        for v in range(n):
            if v not in done and neighbors[v]:
                classes.setdefault(same(v), []).append(v)
        for members in classes.values():
            if len(members) > 1:
                done.update(members)
                rows += [{"kind": evidence.TWINS, "vertices": list(pair)} for pair in zip(members, members[1:])]
    return rows


COUNTED_VERTICES = 40  # Above this, whole-graph edge counts cost more than they prune.
FULL_SETS = 6


def full_rows(n, neighbors, cliques):
    """Full-layers rows for the graph and for a few parts with no spare edge (see check_full)."""
    found, visited = set(), set()
    starts = [set(range(n))] + [neighbors[v] | {v} for v in range(n)]
    starts += [set(q) | {v for u in q for v in neighbors[u] if len(neighbors[v] & set(q)) >= least}
               for q in cliques for least in (3, 5, 6, 7)]
    for start in starts:
        chosen = set(start)
        while len(chosen) >= 8 and frozenset(chosen) not in visited:
            visited.add(frozenset(chosen))
            degree = {v: len(neighbors[v] & chosen) for v in chosen}
            if sum(degree.values()) == 2 * (6 * len(chosen) - 12):
                found.add(frozenset(chosen))
            chosen.discard(min(sorted(chosen), key=degree.get))
    ranked = sorted(found, key=lambda s: (len(s), sorted(s)))
    return [{"kind": evidence.FULL, "vertices": sorted(s)} for s in ranked[:FULL_SETS]]


def separator_rows(nx, n, edges, full):
    """A tight-separator row for each full-layers set with a cut of at most four vertices.

    Such a row alone refutes the graph (see check_separator).
    """
    rows, graph = [], load_graph(nx, n, edges)
    for row in full:
        part = graph.subgraph(row["vertices"])
        cut = [] if not nx.is_connected(part) else nx.minimum_node_cut(part)
        if len(cut) <= 4:
            rows.append({"kind": evidence.SEPARATOR, "vertices": sorted(cut), "within": row["vertices"]})
    return rows


def row_key(row):
    if isinstance(row, dict):
        return (frozenset(map(tuple, row["first"])), frozenset(map(tuple, row["second"])))
    return (frozenset(row), frozenset())


def contraction_row(clique, branch, core, first, second):
    return {"kind": evidence.CONTRACTION, "clique": sorted(clique), "branch": sorted(branch),
            "core": sorted(core), "first": sorted(map(list, first)),
            "second": sorted(map(list, second))}


def edge_contraction_rows(edges, neighbors, cliques):
    """Static K9 cuts that contract one edge ry onto r (see check_contraction)."""
    rows, keys = [], set()
    for clique in cliques:
        members = set(clique)
        for u, v in edges:
            if u in members or v in members:
                continue
            for r, y in ((u, v), (v, u)):
                need = [q for q in clique if q not in neighbors[r]]
                if not need or any(q not in neighbors[y] for q in need):
                    continue
                first = [edge(r, y)] + [edge(q, y) for q in need]
                row = contraction_row(clique, (r, y), (r,), first, ())
                if row_key(row) not in keys:
                    keys.add(row_key(row))
                    rows.append(row)
    return rows


def _prune_core(component, far, missing, neighbors):
    """Shrink a far-layer-connected set while it still meets every missing vertex."""
    root = min(component)
    tree = {v: set() for v in component}
    seen, stack = {root}, [root]
    while stack:
        x = stack.pop()
        for u in sorted(far[x] & component - seen):
            seen.add(u)
            tree[x].add(u)
            tree[u].add(x)
            stack.append(u)
    core = set(component)
    changed = True
    while changed:
        changed = False
        for v in sorted(core):
            rest = core - {v}
            if rest and len(tree[v] & core) <= 1 and all(neighbors[q] & rest for q in missing):
                core, changed = rest, True
    return sorted(core)


def _contraction_in(clique, members, component, near, far, neighbors):
    """A violated K9 cut whose branch set lies in one near-layer component, if any."""
    missing = [q for q in clique if not near[q] & component]
    best = None
    for r in sorted(component):
        if all(q in neighbors[r] for q in missing):
            score = len(neighbors[r] & members)
            if best is None or score > best[0]:
                best = (score, r)
    if best is not None:
        core = [best[1]]
    else:
        core, seen = None, set()
        for start in sorted(component):
            if start in seen:
                continue
            piece, stack = {start}, [start]
            seen.add(start)
            while stack:
                for u in far[stack.pop()] & component - seen:
                    seen.add(u)
                    piece.add(u)
                    stack.append(u)
            if len(piece) > 1 and all(neighbors[q] & piece for q in missing):
                core = _prune_core(piece, far, missing, neighbors)
                break
        if core is None:
            return None
    core_set = set(core)
    root = core[0]
    parent, depth, order = {root: None}, {root: 0}, [root]
    for x in order:
        for u in sorted(near[x] & component):
            if u not in parent:
                parent[u], depth[u] = x, depth[x] + 1
                order.append(u)
    targets, contacts = set(core), []
    for q in clique:
        if not neighbors[q] & core_set:
            y = min(near[q] & component, key=lambda w: (depth[w], w))
            contacts.append(edge(q, y))
            targets.add(y)
    branch, tree_edges = set(), set()
    for x in targets:
        while x not in branch:
            branch.add(x)
            if parent[x] is None:
                break
            tree_edges.add(edge(x, parent[x]))
            x = parent[x]
    second, seen, stack = [], {root}, [root]
    while stack:
        x = stack.pop()
        for u in sorted(far[x] & core_set - seen):
            seen.add(u)
            second.append(edge(x, u))
            stack.append(u)
    return contraction_row(clique, branch, core, tree_edges | set(contacts), second)


def contraction_cuts(n, neighbors, cliques, parts, keys, limit):
    """K9-contraction cuts violated by a proposed split. Complete for this lemma."""
    layers = [evidence.adjacency(n, part) for part in parts]
    rows = []
    for clique in cliques:
        members = set(clique)
        for near, far in ((layers[0], layers[1]), (layers[1], layers[0])):
            seen = set(members)
            for start in range(n):
                if start in seen:
                    continue
                component, stack = {start}, [start]
                seen.add(start)
                while stack:
                    for u in near[stack.pop()] - seen:
                        seen.add(u)
                        component.add(u)
                        stack.append(u)
                if len(component) < 2:
                    continue
                row = _contraction_in(clique, members, component, near, far, neighbors)
                if row is not None and row_key(row) not in keys:
                    keys.add(row_key(row))
                    rows.append(row)
                    if len(rows) >= limit:
                        return rows
    return rows


FAR = 10**6


def _pieces(vertices, layer):
    """The connected pieces of a layer on the given vertices."""
    left, out = set(vertices), []
    while left:
        piece, stack = set(), [left.pop()]
        while stack:
            x = stack.pop()
            piece.add(x)
            new = layer[x] & left
            left -= new
            stack.extend(new)
        out.append(piece)
    return out


def _distances(clique, layer):
    """For each outside vertex, its layer distance to each clique vertex around the clique."""
    members, reach = set(clique), {}
    for i, q in enumerate(clique):
        frontier, seen, length = layer[q] - members, set(members), 1
        while frontier:
            seen |= frontier
            following = set()
            for u in frontier:
                reach.setdefault(u, [FAR] * len(clique))[i] = length
                following |= layer[u]
            frontier, length = following - seen, length + 1
    return reach


def _layer_tree(layer, root, clique, wanted):
    """Union of shortest paths in one layer from `root` to the wanted clique vertices."""
    parent, rank, order = {root: None}, {root: 0}, [root]
    members = set(clique)
    for x in order:
        for u in sorted(layer[x] - members):
            if u not in parent:
                parent[u], rank[u] = x, len(order)
                order.append(u)
    branch, used = {root}, set()
    for q in wanted:
        x = min((u for u in layer[q] if u in rank), key=lambda u: (u not in branch, rank[u]))
        used.add(edge(q, x))
        while x not in branch:
            branch.add(x)
            used.add(edge(x, parent[x]))
            x = parent[x]
    return branch, used


def _trim(branch, used, keep):
    """Drop tree leaves that no contact edge needs, except the vertices in `keep`."""
    changed = True
    while changed:
        changed = False
        for v in sorted(branch - keep):
            touching = [e for e in used if v in e]
            if len(touching) <= 1:
                branch.discard(v)
                used.difference_update(touching)
                changed = True


def _merge_row(clique, zones, near, far, reach1, reach2, neighbors):
    """A cheap merge record for this K8, zone list and pair of layers, if there is one."""
    nothing = [FAR] * len(clique)
    roots = sorted({*reach1, *reach2})
    index = {q: i for i, q in enumerate(clique)}
    best = planarity.merge_roots(
        [reach1.get(u, nothing) for u in roots], [reach2.get(u, nothing) for u in roots],
        [{i for i, q in enumerate(clique) if q in neighbors[u]} for u in roots],
        [{index[q] for q in zone} for zone in zones], FAR)
    if best is None:
        return None
    root2, chosen = roots[best[0]], [roots[u] for u in best[1]]
    two, by_far, plan = reach2.get(root2, nothing), [], []
    for zone, root in zip(zones, chosen):
        one, wanted = reach1.get(root, nothing), []
        for q in zone:
            if root == root2 and root in neighbors[q]:
                continue
            (wanted if one[index[q]] <= two[index[q]] else by_far).append(q)
        plan.append((zone, root, wanted))
    other, second = _layer_tree(far, root2, clique, by_far)
    parts, first = [], set()
    for zone, root, wanted in plan:
        branch, used = _layer_tree(near, root, clique, wanted)
        # A vertex on both trees meets its graph neighbours whichever layer the edge is in.
        shared = branch & other
        used = {e for e in used if not any(q in e and neighbors[q] & shared for q in wanted)}
        _trim(branch, used, shared | {root})
        parts.append([sorted(zone), sorted(branch)])
        first |= used
    for i, one in enumerate(zones):
        for two in zones[i + 1:]:
            second.update(edge(a, b) for a in one for b in two)
    return {"kind": evidence.MERGE, "clique": sorted(clique), "zones": parts, "other": sorted(other),
            "first": sorted(map(list, first)), "second": sorted(map(list, second))}


def merge_cuts(n, neighbors, cliques, parts, keys, limit):
    """K9-merge cuts violated by a proposed split, shortest first (see check_merge)."""
    layers = [evidence.adjacency(n, part) for part in parts]
    found = {}
    for clique in cliques:
        members = frozenset(clique)
        outside = [v for v in range(n) if v not in members]
        # What each outside piece of a layer touches decides whether any cut is violated.
        touch = [{frozenset().union(*(layer[v] for v in piece)) & members
                  for piece in _pieces(outside, layer)} | {frozenset()} for layer in layers]
        reach = None
        for i, j in ((0, 1), (1, 0)):
            pieces = _pieces(clique, layers[i])
            plans = [[members]] if i == 0 else []
            if 1 < len(pieces) <= 6:
                for mask in range(1, 1 << (len(pieces) - 1)):
                    side = frozenset().union(*(p for k, p in enumerate(pieces) if mask >> k & 1))
                    plans.append([side, members - side])
                if len(pieces) > 2:
                    plans.append(pieces)
            for zones in plans:
                if not any(all(any(zone <= one | two for one in touch[i]) for zone in zones)
                           for two in touch[j]):
                    continue
                if reach is None:
                    reach = [_distances(clique, layer) for layer in layers]
                row = _merge_row(list(clique), [sorted(z) for z in zones], layers[i], layers[j],
                                 reach[i], reach[j], neighbors)
                if row is not None and row_key(row) not in keys:
                    found.setdefault(row_key(row), row)
                break
    rows = sorted(found.items(), key=lambda item: len(item[1]["first"]) + len(item[1]["second"]))[:limit]
    keys.update(key for key, _ in rows)
    return [row for _, row in rows]


def read_cut_log(path, n, edges):
    """Resume validated cuts. A partly written final line is discarded."""
    if not path.is_file():
        return []
    raw = path.read_bytes()
    complete = raw[:raw.rfind(b"\n") + 1]
    if len(complete) != len(raw):
        with path.open("r+b") as handle:
            handle.truncate(len(complete))
    universe = set(edges)
    rows = []
    for line in complete.decode("utf-8").splitlines():
        if line.strip():
            rows.append(evidence.validate_obstruction(n, edges, json.loads(line), universe))
    return rows


def anneal_split(nx, directory, n, edges, start, seconds):
    """Flip-annealing of two sphere triangulations (S025). Positive evidence only."""
    if __package__:
        from .earth_moon_anneal import anneal_cover
    else:
        from earth_moon_anneal import anneal_cover

    seed = int.from_bytes(os.urandom(4), "little")
    result = anneal_cover(n, list(edges), start, seconds, seed, restart=max(30.0, seconds / 4))
    split = result.pop("split")
    if split is not None:
        result["split_saved"] = try_layers(nx, directory, n, split)
    return result


def search_split(nx, directory, n, edges, hint, seed, budget=None):
    from pysat.solvers import Cadical153, Glucose4

    started = time.monotonic()
    clique9, cliques = clique_scan(nx, n, edges)
    if clique9:
        evidence.write_json(directory / "clique9.json", clique9)
        return "K9_SUBGRAPH"
    if seed and not all(nx.check_planarity(load_graph(nx, n, part))[0] for part in seed):
        raise ValueError("a supplied partial layer is nonplanar")
    neighbors = evidence.adjacency(n, edges)
    positions = {edge: i for i, edge in enumerate(edges, 1)}
    twins = twin_rows(n, neighbors)
    full = full_rows(n, neighbors, cliques)
    cuts = separator_rows(nx, n, edges, full)
    rules = [{"kind": evidence.NO_COUNTS}] * (n > COUNTED_VERTICES) + twins + full + cuts
    static = edge_contraction_rows(edges, neighbors, cliques)
    log = directory / CUT_LOG
    learned = read_cut_log(log, n, edges)
    keys = {row_key(row) for row in static + learned}
    counts = {"kuratowski_cuts": sum(not isinstance(row, dict) for row in learned),
              "contraction_cuts": sum(isinstance(row, dict) and row["kind"] == evidence.CONTRACTION
                                      for row in learned),
              "merge_cuts": sum(isinstance(row, dict) and row["kind"] == evidence.MERGE for row in learned),
              "static_contraction_cuts": len(static), "k8_subgraphs": len(cliques),
              "twin_orders": len(twins), "full_layer_sets": len(full), "tight_separators": len(cuts),
              "resumed_cuts": len(learned), "iterations": 0}
    report = {"phase": "partition_search", "engine": ENGINE, **counts}
    evidence.write_json(directory / "progress.json", report)
    greedy = greedy_split(nx, n, edges, seed)
    if sum(map(len, greedy)) == len(edges) and try_layers(nx, directory, n, greedy):
        return "GREEDY_SPLIT"
    # A rejected hint may put almost every edge in one layer. Use the more
    # balanced split as a phase suggestion and leave all edges movable.
    preferred = max((greedy, hint), key=lambda parts: min(map(len, parts)) if parts else -1)
    # Keep the phase suggestion consistent with the first-edge symmetry unit.
    first = set(preferred[1] if edges[0] in preferred[0] else preferred[0])
    _, initial_clauses = evidence.partition_formula(n, edges, rules + static + learned)
    last_report = time.monotonic()
    # CaDiCaL ignores phase suggestions for variables it has not seen.
    with Cadical153(bootstrap_with=[*initial_clauses, [len(edges), -len(edges)]]) as solver, \
            log.open("a", encoding="utf-8", newline="\n") as journal:
        solver.set_phases([i if e in first else -i for e, i in positions.items()])
        annealed = False
        while solver.solve():
            counts["iterations"] += 1
            spent = time.monotonic() - started
            if not annealed and spent > min(ANNEAL_AFTER_SECONDS, 0.2 * (budget or math.inf)):
                # No quick refutation. Spend a slice of the budget looking for a
                # split before going on with the exact search.
                annealed = True
                share = ANNEAL_MAX_SECONDS if budget is None else min(
                    ANNEAL_MAX_SECONDS, 0.2 * budget, max(0.0, budget - spent - 5))
                if n <= ANNEAL_MAX_VERTICES and share >= 10:
                    evidence.write_json(directory / "progress.json",
                                        dict(report, phase="split_annealing", anneal_seconds=share))
                    report["anneal"] = anneal_split(nx, directory, n, edges, greedy, share)
                    if report["anneal"].get("split_saved"):
                        evidence.write_json(directory / "progress.json", report)
                        return "ANNEALED_SPLIT"
            model = {literal for literal in solver.get_model() if literal > 0}
            parts = ([], [])
            for e, index in positions.items():
                parts[0 if index in model else 1].append(e)
            found = [planarity.kuratowski(n, layer, KURATOWSKI_TRIES, KURATOWSKI_CUTS, counts["iterations"])
                     for layer in parts]
            if not any(found):
                if not try_layers(nx, directory, n, parts):
                    raise RuntimeError("the two planarity tests disagree")
                return "EXACT_SPLIT"
            new = []
            for row in found[0] + found[1]:
                row = evidence.normalize_edges(row, n)
                if row_key(row) not in keys:
                    keys.add(row_key(row))
                    new.append(row)
            contractions = contraction_cuts(n, neighbors, cliques, parts, keys, 32)
            merges = merge_cuts(n, neighbors, cliques, parts, keys, 32)
            counts["merge_cuts"] += len(merges)
            contractions += merges
            counts["kuratowski_cuts"] += len(new)
            counts["contraction_cuts"] += len(contractions) - len(merges)
            for row in new + contractions:
                if isinstance(row, dict):
                    evidence.check_cut(n, edges, row)  # never learn an unsound cut
                learned.append(row)
                first_side, second_side = evidence.obstruction_sides(row)
                literals = ([positions[e] for e in first_side]
                            + [-positions[e] for e in second_side])
                solver.add_clause(literals)
                solver.add_clause([-literal for literal in literals])
                journal.write(json.dumps(row if isinstance(row, dict) else [list(e) for e in row],
                                         separators=(",", ":")) + "\n")
            journal.flush()
            if time.monotonic() - last_report > 15:
                last_report = time.monotonic()
                report.update(counts)
                evidence.write_json(directory / "progress.json", report)
    obstructions = rules + static + learned
    evidence.write_json(directory / "obstructions.json",
                        [row if isinstance(row, dict) else [list(e) for e in row]
                         for row in obstructions])
    report.update(counts, phase="partition_proof_generation")
    evidence.write_json(directory / "progress.json", report)
    nv, clauses = evidence.partition_formula(n, edges, obstructions)
    # Produce a fresh trace of the final static formula. Search-time SAT calls
    # and learned clauses are deliberately absent from the evidence.
    with Glucose4(bootstrap_with=clauses, with_proof=True) as solver:
        if solver.solve():
            flush_c_streams()
            raise RuntimeError("incremental partition UNSAT disagrees with the final CNF")
        write_proof(directory, "nonbiplanar", nv, clauses, solver)
    return "PARTITION_PROOF_EXPORTED"


def worker(directory, split_first, budget=None):
    import networkx as nx

    n, edges, _ = evidence.read_graph(directory / "graph.json")
    hint_path = directory / "input-layers.json"
    hint = evidence.read_graph(hint_path)[2] if hint_path.is_file() else None
    seed_path = directory / "input-partial-layers.json"
    seed = evidence.read_graph(seed_path)[2] if seed_path.is_file() else None
    candidate = directory / "input-coloring.json"
    word = evidence.read_json(candidate) if candidate.is_file() else None
    progress_path = directory / "progress.json"
    if evidence.density_obstruction(n, edges):
        evidence.write_json(progress_path, {"phase": "done", "split_search": "DENSITY_OBSTRUCTION"})
        return
    prior_layers = directory / "layers.json"
    if prior_layers.is_file():
        evidence.check_split(n, edges, prior_layers)
        split_method = "REPLAYED_SPLIT"
    else:
        split_method = "SUPPLIED_SPLIT" if hint and try_layers(nx, directory, n, hint) else "DEFERRED"
    if word is not None:
        evidence.write_json(directory / "coloring.json", word)
    if split_first and split_method == "DEFERRED":
        evidence.write_json(progress_path, {"phase": "partition_search"})
        split_method = search_split(nx, directory, n, edges, hint, seed, budget)
        if split_method in {"K9_SUBGRAPH", "PARTITION_PROOF_EXPORTED"}:
            last = evidence.read_json(progress_path) if progress_path.is_file() else {}
            evidence.write_json(progress_path, dict(last, phase="done", split_search=split_method))
            return

    last = evidence.read_json(progress_path) if progress_path.is_file() else {}
    evidence.write_json(progress_path, dict(last, phase="nine_colour_search",
                                            split_search=split_method))
    greedy = nx.coloring.greedy_color(load_graph(nx, n, edges), strategy="DSATUR")
    colouring = [greedy[v] for v in range(n)]
    if word is not None and len(set(word)) < len(set(colouring)):
        colouring = word
    greedy_count = len(set(colouring))
    if greedy_count <= 9:
        nine = colouring
    elif (directory / "non9.drat").is_file():
        nine = None  # The parent replays the retained proof against this graph.
    else:
        nine = colour(directory, n, edges, 9)
    if nine is not None:
        evidence.write_json(directory / "coloring.json", nine)
        evidence.write_json(progress_path, {"phase": "done", "split_search": split_method})
        return

    evidence.write_json(progress_path, {"phase": "ten_colour_search", "split_search": split_method})
    ten = colouring if greedy_count == 10 else colour(directory, n, edges, 10)
    if ten is not None:
        evidence.write_json(directory / "coloring.json", ten)
    if split_method == "DEFERRED":
        evidence.write_json(progress_path, {"phase": "partition_search"})
        split_method = search_split(nx, directory, n, edges, hint, seed, budget)
    last = evidence.read_json(progress_path) if progress_path.is_file() else {}
    evidence.write_json(progress_path, dict(last, phase="done", split_search=split_method))


def prepare_input(source, directory):
    n, edges, hint = evidence.read_graph(source)
    evidence.write_json(directory / "graph.json", {"num_vertices": n, "edges": edges})
    if hint:
        evidence.write_json(directory / "input-layers.json",
                            {"num_vertices": n, "edges_part1": hint[0], "edges_part2": hint[1]})
    if source.suffix.lower() == ".json":
        data = evidence.read_json(source)
        if "partial_layers" in data:
            parts = data["partial_layers"]
            if hint is not None or not isinstance(parts, list) or len(parts) != 2:
                raise ValueError("expected two partial layers alongside the full edge list")
            first, second = (evidence.normalize_edges(part, n) for part in parts)
            union = evidence.normalize_edges(first + second, n)
            if len(union) == len(edges) or not set(edges).issuperset(union):
                raise ValueError("partial layers must be a disjoint proper subset of the full graph")
            evidence.write_json(directory / "input-partial-layers.json",
                                {"num_vertices": n, "edges_part1": first, "edges_part2": second})
        word = data.get("coloring")
        if isinstance(word, list) and all(type(c) is int for c in word):
            labels = {c: i for i, c in enumerate(sorted(set(word)))}
            normalized = [labels[c] for c in word]
            try:
                evidence.check_colouring(n, edges, normalized, 10)
            except ValueError:
                return  # Supplied colours are optional hints, never evidence.
            evidence.write_json(directory / "input-coloring.json", normalized)


# A detached runner has no console; keep its workers from opening windows.
NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0)


def kill_tree(process):
    """Stop a worker and anything it started (venv launchers spawn a child)."""
    if os.name == "nt":
        subprocess.run(["taskkill", "/F", "/T", "/PID", str(process.pid)],
                       capture_output=True, check=False, creationflags=NO_WINDOW)
    process.kill()
    process.wait()


def run_worker(directory, args, stop=None):
    """Run the search in a child process until it ends, times out or is stopped."""
    budget = getattr(args, "seconds", None)
    command = [sys.executable, str(Path(__file__).resolve()), "_solve",
               str(directory.resolve()), str(int(args.split_first)),
               "none" if budget is None else repr(float(budget))]
    deadline = None if budget is None else time.monotonic() + budget
    log = directory / "worker-stderr.txt"
    with log.open("w", encoding="utf-8") as stderr:
        process = subprocess.Popen(command, stdout=subprocess.DEVNULL, stderr=stderr,
                                   creationflags=NO_WINDOW)
        while True:
            try:
                code = process.wait(timeout=1.0)
            except subprocess.TimeoutExpired:
                if stop is not None and stop.is_set():
                    kill_tree(process)
                    search = "STOPPED"
                    break
                if deadline is not None and time.monotonic() > deadline:
                    kill_tree(process)
                    search = "TIMEOUT"
                    break
            else:
                search = "FINISHED" if code == 0 else "ERROR"
                break
    # A scanner may briefly hold the just-closed log; cleanup must never fail a search.
    for delay in (0.2, 0.5, 1.0, 2.0, None):
        try:
            if search == "ERROR":
                log.replace(directory / "worker-error.txt")
            elif log.stat().st_size == 0:
                log.unlink()
            break
        except PermissionError:
            if delay is None:
                break
            time.sleep(delay)
    return search


def check_one(source, directory, args, checker, stop=None):
    prepare_input(source, directory)
    start = time.monotonic()
    search = run_worker(directory, args, stop)
    search_seconds = round(time.monotonic() - start, 3)
    progress = directory / "progress.json"
    if any(directory.glob("*.drat")):
        last = evidence.read_json(progress) if progress.is_file() else {}
        evidence.write_json(progress, dict(last, phase="certificate_replay"))
    report = evidence.replay(directory, checker, args.proof_seconds)
    report.update(source=str(source.resolve()), search=search, search_seconds=search_seconds,
                  budget_seconds=getattr(args, "seconds", None), engine=ENGINE)
    if progress.is_file():
        report["progress"] = evidence.read_json(progress)
    if (directory / "input-layers.json").is_file():
        # Report whether the saved partition is the supplied one, if available.
        layers_path = directory / "layers.json"
        saved = evidence.read_graph(layers_path)[2] if layers_path.is_file() else None
        _, _, given = evidence.read_graph(directory / "input-layers.json")
        report["supplied_split_used"] = saved == given
    seed_path = directory / "input-partial-layers.json"
    if seed_path.is_file():
        _, _, partial = evidence.read_graph(seed_path)
        report["supplied_partial_layer_edge_counts"] = list(map(len, partial))
    if report["verdict"] == "EXACT_TEN_BIPLANAR":
        witness = evidence.read_json(directory / "layers.json")
        witness.update(chromatic_number=10, coloring=evidence.read_json(directory / "coloring.json"),
                       provenance=report["source"], graph_sha256=report["graph_sha256"],
                       non9_evidence={"cnf": "non9.cnf", "proof": "non9.drat",
                                      **report["proofs"]["non9"]})
        evidence.write_json(directory / "witness.json", witness)
    return report


def positive_seconds(value):
    seconds = float(value)
    if not math.isfinite(seconds) or seconds <= 0:
        raise argparse.ArgumentTypeError("expected a finite positive time in seconds")
    return seconds


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    check = commands.add_parser("check", help="check one or more labelled graphs")
    check.add_argument("inputs", nargs="+", type=Path)
    check.add_argument("--out", required=True, type=Path, help="new output directory")
    check.add_argument("--split-first", action="store_true", help="check geometry before colouring")
    repo = commands.add_parser("frontier", help="check a curated set of the repository's open targets")
    repo.add_argument("--list", action="store_true", help="show the available repository targets")
    repo.add_argument("--only", action="append", choices=frontier.FRONTIER, help="select a target")
    repo.add_argument("--out", type=Path, help="new output directory")
    repo.set_defaults(split_first=True)
    for command in (check, repo):
        command.add_argument("--seconds", type=positive_seconds, default=60,
                             help="search seconds per graph")
    verify = commands.add_parser("verify", help="independently replay one graph's evidence")
    verify.add_argument("directory", type=Path)
    verify.add_argument("--input", type=Path, help="original graph to compare with the evidence")
    for command in (check, repo, verify):
        command.add_argument("--drat-trim", type=Path, help="path to independent DRAT checker")
        command.add_argument("--proof-seconds", type=positive_seconds, default=30,
                             help="time limit per DRAT proof")
    args = parser.parse_args()
    if args.command == "frontier":
        if args.list:
            for name, (n, m, _, note, placed) in frontier.FRONTIER.items():
                display = f"{placed}/{m} edges in the saved partial split" if placed else "no same-label seed"
                print(f"{name}  {n} vertices, {m} edges, {display}  {note.as_posix()}")
            return 0
        if args.out is None:
            parser.error("frontier requires --out unless listing targets")
    try:
        checker = evidence.find_checker(args.drat_trim)
        if args.command == "verify":
            if args.input:
                n, edges, _ = evidence.read_graph(args.input)
                order, union, _ = evidence.read_graph(args.directory / "graph.json")
                if (order, union) != (n, edges):
                    raise ValueError("evidence graph differs from the original input")
            report = evidence.replay(args.directory, checker, args.proof_seconds)
            print(json.dumps(report, indent=2))
            return int(report["verdict"] == "UNKNOWN" or
                       any(p["status"] == "REJECTED" for p in report["proofs"].values()))

        # Fail early with a clear install error, before creating a batch directory.
        import networkx  # noqa: F401
        from pysat.solvers import Cadical153, Glucose4  # noqa: F401

        args.out.mkdir(parents=True, exist_ok=False)
        if args.command == "frontier":
            selected = dict.fromkeys(args.only or frontier.FRONTIER)
            inputs = args.out / "inputs"
            inputs.mkdir()
            args.inputs = []
            for name in selected:
                source = inputs / f"{name}.json"
                evidence.write_json(source, frontier.load_candidate(name))
                args.inputs.append(source)
        summaries = []
        for index, source in enumerate(args.inputs, 1):
            directory = args.out / f"{index:03d}-{source.stem}"
            directory.mkdir()
            try:
                report = check_one(source, directory, args, checker)
            except (OSError, ValueError, RuntimeError) as exc:
                report = {"source": str(source), "verdict": "ERROR", "error": str(exc)}
            if args.command == "frontier":
                report["frontier_source"] = evidence.read_json(source)["provenance"]
            evidence.write_json(directory / "result.json", report)
            summaries.append({"directory": directory.name, **report})
            evidence.write_json(args.out / "summary.json", summaries)
            print(f"{directory.name}  {report['verdict']}", flush=True)
        return int(any(r["verdict"] in {"ERROR", "UNKNOWN"} or r.get("search") == "ERROR"
                       or any(p["status"] == "REJECTED" for p in r.get("proofs", {}).values())
                       for r in summaries))
    except (OSError, ValueError, RuntimeError, ImportError) as exc:
        print(f"earth_moon_solver: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    if len(sys.argv) in (4, 5) and sys.argv[1] == "_solve":
        limit = sys.argv[4] if len(sys.argv) == 5 else "none"
        worker(Path(sys.argv[2]), sys.argv[3] == "1", None if limit == "none" else float(limit))
    else:
        sys.exit(main())
