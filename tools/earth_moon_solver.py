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
else:
    import earth_moon_certificate as evidence
    import earth_moon_frontier as frontier


def write_proof(directory, name, n_vars, clauses, solver):
    path = directory / f"{name}.cnf"
    temporary = path.with_suffix(".cnf.tmp")
    with temporary.open("wb") as handle:
        handle.writelines(evidence.dimacs_lines(n_vars, clauses))
    temporary.replace(path)

    # PySAT's Windows wheel writes through a duplicate C FILE handle.
    # Flush before reading the Glucose ASCII trace from Python's handle.
    if os.name == "nt":
        ctypes.CDLL("ucrtbase").fflush(None)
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
            model = {literal for literal in solver.get_model() if literal > 0}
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


def search_split(nx, directory, n, edges, hint, seed):
    from pysat.solvers import Cadical153, Glucose4
    if __package__:
        from .biplanar_cegar import is_kuratowski_subdivision
    else:
        from biplanar_cegar import is_kuratowski_subdivision

    core = nx.k_core(load_graph(nx, n, edges), k=8)
    for clique in islice(nx.find_cliques(core), 2048):
        if len(clique) >= 9:
            evidence.write_json(directory / "clique9.json", sorted(clique[:9]))
            return "K9_SUBGRAPH"
    if seed and not all(nx.check_planarity(load_graph(nx, n, part))[0] for part in seed):
        raise ValueError("a supplied partial layer is nonplanar")
    greedy = greedy_split(nx, n, edges, seed)
    if sum(map(len, greedy)) == len(edges) and try_layers(nx, directory, n, greedy):
        return "GREEDY_SPLIT"
    positions = {edge: i for i, edge in enumerate(edges, 1)}
    # A rejected hint may put almost every edge in one layer. Use the more
    # balanced split as a phase suggestion and leave all edges movable.
    preferred = max((greedy, hint), key=lambda parts: min(map(len, parts)) if parts else -1)
    # Keep the phase suggestion consistent with the first-edge symmetry unit.
    first = set(preferred[1] if edges[0] in preferred[0] else preferred[0])
    checkpoint = directory / "partition-checkpoint.json"
    obstructions = []
    if checkpoint.is_file():
        saved = evidence.read_json(checkpoint)
        for raw in saved.get("obstructions", []):
            row = evidence.normalize_edges(raw, n)
            if not positions.keys() >= set(row) or not is_kuratowski_subdivision(row):
                raise ValueError("partition checkpoint contains an invalid obstruction")
            obstructions.append(row)
    evidence.write_json(directory / "progress.json",
                        {"phase": "partition_search", "kuratowski_cuts": len(obstructions),
                         "resumed_cuts": len(obstructions)})
    next_checkpoint = len(obstructions) + 32
    _, initial_clauses = evidence.partition_formula(n, edges, obstructions)
    # CaDiCaL ignores phase suggestions for variables it has not seen.
    with Cadical153(bootstrap_with=[*initial_clauses, [len(edges), -len(edges)]]) as solver:
        solver.set_phases([i if e in first else -i for e, i in positions.items()])
        while solver.solve():
            model = {literal for literal in solver.get_model() if literal > 0}
            parts = ([], [])
            for edge, index in positions.items():
                parts[0 if index in model else 1].append(edge)
            checked = [nx.check_planarity(load_graph(nx, n, layer), counterexample=True)
                       for layer in parts]
            if all(planar for planar, _ in checked):
                save_layers(directory, n, parts, [embedding for _, embedding in checked])
                return "EXACT_SPLIT"
            previous = len(obstructions)
            for planar, obstruction in checked:
                if not planar:
                    row = evidence.normalize_edges(list(obstruction.edges), n)
                    obstructions.append(row)
                    literals = [positions[e] for e in row]
                    solver.add_clause(literals)
                    solver.add_clause([-literal for literal in literals])
            if len(obstructions) >= next_checkpoint:
                evidence.write_json(checkpoint, {"obstructions": obstructions})
                next_checkpoint = len(obstructions) + min(512, max(32, len(obstructions) // 8))
            if len(obstructions) // 50 != previous // 50:
                evidence.write_json(directory / "progress.json",
                                    {"phase": "partition_search", "kuratowski_cuts": len(obstructions)})
    evidence.write_json(checkpoint, {"obstructions": obstructions})
    evidence.write_json(directory / "obstructions.json", obstructions)
    evidence.write_json(directory / "progress.json",
                        {"phase": "partition_proof_generation", "kuratowski_cuts": len(obstructions)})
    nv, clauses = evidence.partition_formula(n, edges, obstructions)
    # Produce a fresh trace of the final static formula. Search-time SAT calls
    # and learned clauses are deliberately absent from the evidence.
    with Glucose4(bootstrap_with=clauses, with_proof=True) as solver:
        if solver.solve():
            raise RuntimeError("incremental partition UNSAT disagrees with the final CNF")
        write_proof(directory, "nonbiplanar", nv, clauses, solver)
    return "PARTITION_PROOF_EXPORTED"


def worker(directory, split_first):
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
        split_method = search_split(nx, directory, n, edges, hint, seed)
        if split_method in {"K9_SUBGRAPH", "PARTITION_PROOF_EXPORTED"}:
            evidence.write_json(progress_path, {"phase": "done", "split_search": split_method})
            return

    evidence.write_json(progress_path, {"phase": "nine_colour_search", "split_search": split_method})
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
        split_method = search_split(nx, directory, n, edges, hint, seed)
    evidence.write_json(progress_path, {"phase": "done", "split_search": split_method})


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


def check_one(source, directory, args, checker):
    prepare_input(source, directory)
    start = time.monotonic()
    command = [sys.executable, str(Path(__file__).resolve()), "_solve",
               str(directory.resolve()), str(int(args.split_first))]
    try:
        process = subprocess.run(command, capture_output=True, text=True, errors="replace",
                                 timeout=args.seconds)
    except subprocess.TimeoutExpired:
        search = "TIMEOUT"
    else:
        search = "FINISHED" if process.returncode == 0 else "ERROR"
        if search == "ERROR":
            (directory / "worker-error.txt").write_text(process.stderr, encoding="utf-8")
    search_seconds = round(time.monotonic() - start, 3)
    progress = directory / "progress.json"
    if any(directory.glob("*.drat")):
        last = evidence.read_json(progress) if progress.is_file() else {}
        evidence.write_json(progress, dict(last, phase="certificate_replay"))
    report = evidence.replay(directory, checker, args.proof_seconds)
    report.update(source=str(source.resolve()), search=search, search_seconds=search_seconds)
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
    if len(sys.argv) == 4 and sys.argv[1] == "_solve":
        worker(Path(sys.argv[2]), sys.argv[3] == "1")
    else:
        sys.exit(main())
