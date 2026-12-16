"""Find and replay short geometric proofs for graphs still waiting in the solver queue.

    python prescreen.py find QUEUE      add proofs for unsettled entries to prescreen.jsonl.gz
    python prescreen.py verify          replay every proof in prescreen.jsonl.gz

The finders are the repository's own: satellite capacity, `find_link.py`, `find_contacts.py` and the
forced-pair screen. A proof is kept only if the matching checker accepts it on the labelled graph. A
graph without a proof here stays in the queue; a miss says nothing about it.

The satellite-capacity lemma is proved in lower-bound/SATELLITE_CAPACITY.md. Its board B is tried as
the body a target's record declares, as the guards with their carriers, and as the vertices of highest
degree. The certificate is B, with the induced core `keep` where the bound needs one.
"""

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
import gzip
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
BUNDLE = HERE / "prescreen.jsonl.gz"
sys.path[:0] = [str(HERE.parent / "2026-12-11-frontier-links"), str(HERE.parent / "forced-pair-screen")]

import forced_pairs  # noqa: E402
import satellite_capacity  # noqa: E402
import verify_contacts  # noqa: E402
import verify_links  # noqa: E402


def declared_boards(record, n):
    """Sets a target's own record names: its body, and its guards with their carriers."""
    boards = []
    body = record.get("body_n")
    if type(body) is int and 3 <= body <= n:
        boards.append(("declared body", range(body)))
    elif isinstance(record.get("body_edges"), list):
        boards.append(("declared body", {v for e in record["body_edges"] for v in e}))
    taps = set()

    def collect(value):
        if type(value) is int:
            taps.add(value)
        elif isinstance(value, list):
            for item in value:
                collect(item)

    modules = [m for value in record.values() if isinstance(value, list) for m in value if isinstance(m, dict)]
    for holder in (record, *modules):
        if any(key in holder for key in ("guard", "guards")):
            for key in ("guard", "guards", "carrier", "carriers", "ports", "portsets"):
                collect(holder.get(key))
    if taps and all(0 <= v < n for v in taps):
        boards.append(("guards and carriers", taps))
    return boards


def satellite(n, edges, declared=()):
    """Try each declared board, then the highest-degree vertices. Returns a certificate or None."""
    for board in [*(board for _, board in declared if len(board) >= 3), None]:
        proof = satellite_capacity.find(n, edges, hint=board)
        if proof is not None:
            return proof
    return None


def read_boards(entries):
    """The sets declared by the repository records that each queue entry came from."""
    sys.path.insert(0, str(HERE.parents[2] / "tools"))
    import earth_moon_inventory as inventory

    wanted, found = defaultdict(dict), defaultdict(list)
    for entry in entries:
        for origin in entry["origins"]:
            wanted[origin["path"]].setdefault(origin["record"], []).append(entry)
    for name, places in wanted.items():
        path = inventory.ROOT / name
        if not path.is_file():
            continue
        for location, value in inventory.read_records(path):
            for record, selector, _ in inventory.records(value, location):
                for entry in places.get(selector, ()):
                    found[entry["id"]] += [(how, sorted(board)) for how, board in
                                           declared_boards(record, entry["vertices"])]
    return found


def check(row):
    n, edges = row["n"], set(map(tuple, row["edges"]))
    if len(edges) != len(row["edges"]) or not all(0 <= u < v < n for u, v in edges):
        raise ValueError(f"{row['id']}: invalid labelled graph")
    if verify_links.graph_digest(n, edges) != row["sha256"]:
        raise ValueError(f"{row['id']}: graph digest differs")
    proof = row["proof"]
    if row["method"] == "link":
        return "link " + verify_links.small(n, edges, proof)
    if row["method"] == "contacts":
        return "contacts " + verify_contacts.check_contact(n, edges, proof)
    if row["method"] == "forced-pair":
        forced_pairs.verify(n, edges, proof)
        return "forced-pair " + proof["rule"]
    if row["method"] == "satellite-capacity":
        satellite_capacity.verify(n, sorted(edges), proof)
        return "satellite-capacity"
    raise ValueError(f"{row['id']}: unknown method")


def search(job):
    import find_contacts
    import find_link

    key, path, declared = job
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    n, edges = data["num_vertices"], sorted(map(tuple, data["edges"]))
    row = {"id": key, "sha256": verify_links.graph_digest(n, edges), "n": n, "edges": edges}
    finders = [("satellite-capacity", lambda *graph: satellite(*graph, declared)),
               ("link", find_link.find), ("contacts", find_contacts.find),
               ("forced-pair", lambda *graph: forced_pairs.screen(*graph).get("certificate"))]
    for method, finder in finders:
        proof = finder(n, edges)
        if proof is not None:
            row.update(method=method, proof=proof)
            check(row)
            return row
    return None


def saved():
    if not BUNDLE.is_file():
        return []
    return [json.loads(line) for line in gzip.decompress(BUNDLE.read_bytes()).splitlines()]


def waiting(queue):
    """The queue entries that neither a search nor a repository proof has settled."""
    entries = json.loads((queue / "queue.json").read_text(encoding="utf-8"))["entries"]
    verdicts = {row["id"]: row["verdict"] for row in
                json.loads((queue / "queue-status.json").read_text(encoding="utf-8"))["entries"]}
    return [e for e in entries if "settled" not in e
            and verdicts.get(e["id"], "PENDING") in {"PENDING", "UNKNOWN", "ERROR"}]


def find(queue, workers):
    rows = saved()
    done = {row["sha256"] for row in rows}
    entries = [e for e in waiting(queue) if e["labelled_sha256"] not in done]
    boards = read_boards(entries)
    work = [(e["id"], str(queue / e["input"]), boards.get(e["id"], [])) for e in entries]
    with ProcessPoolExecutor(workers) as pool:
        found = [row for row in pool.map(search, work) if row]
    rows += found
    body = "".join(json.dumps(row, separators=(",", ":")) + "\n" for row in rows).encode("ascii")
    BUNDLE.write_bytes(gzip.compress(body, mtime=0))
    print(f"searched {len(work)} graphs, found {len(found)} proofs")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    command = commands.add_parser("find")
    command.add_argument("queue", type=Path)
    command.add_argument("--workers", type=int, default=6)
    commands.add_parser("verify")
    face = commands.add_parser("common-face", help="construct a compatible partition on up to three joint-face ports")
    face.add_argument("chart", type=Path)
    face.add_argument("--ports", nargs="+", type=int, required=True)
    face.add_argument("--profile", required=True)
    dock = commands.add_parser("dock", help="screen a fixed page chart, not the underlying graph")
    dock.add_argument("chart", type=Path)
    dock.add_argument("--prefix", type=int, required=True)
    dock.add_argument("--limit", type=int, default=100000)
    degree = commands.add_parser("degree-nine", help="screen colour extension on two certified boards")
    degree.add_argument("target", type=Path)
    independent = commands.add_parser("independent-nine", help="screen independent receiver banks on two exact boards")
    independent.add_argument("target", type=Path)
    linear = commands.add_parser("linear-hall", help="screen an annotated linear matching-port board")
    linear.add_argument("target", type=Path)
    guard = commands.add_parser("guard-reduction", help="structural reduction for annotated port-only modules")
    guard.add_argument("target", type=Path)
    sparse = commands.add_parser("sparse-dual134", help="colour screen for two receivers on the labelled 29/134 donor")
    sparse.add_argument("target", type=Path)
    double = commands.add_parser("double-apex-budget", help="exact labelled 19-site double-apex colour screen")
    double.add_argument("target", type=Path)
    coface = commands.add_parser("fixed-coface-budget", help="fixed native charts with at most one old page omission")
    coface.add_argument("target", type=Path)
    bipartite = commands.add_parser("bipartite-exterior", help="8-colour plus fixed-owner bipartite extension screen")
    bipartite.add_argument("target", type=Path)
    wheel = commands.add_parser("facial-wheel", help="exact unconstrained single-page facial cycle query")
    wheel.add_argument("target", type=Path)
    wheel.add_argument("--page", type=int, choices=(0, 1), default=0)
    wheel.add_argument("--cycle", nargs="+", type=int, required=True)
    args = parser.parse_args()
    if args.command in ("bipartite-exterior", "facial-wheel"):
        import runpy
        root = HERE.parents[2] / "lower-bound" / "agent-b" / "2026-12-15-positive-cut-cap"
        d = json.loads(args.target.read_text(encoding="utf-8"))
        if args.command == "bipartite-exterior":
            screen = runpy.run_path(str(root / "screen-bipartite-exterior.py"))["screen"]
            print(json.dumps(screen(d)))
        else:
            import networkx as nx
            query = runpy.run_path(str(root / "facial-cycle-wheel.py"))["query"]
            graph = nx.Graph()
            graph.add_nodes_from(range(d["n"]))
            graph.add_edges_from(d["pages"][args.page])
            print(json.dumps({"facial": query(graph, args.cycle), "scope": "one page; unconstrained rotation"}))
        return
    if args.command == "fixed-coface-budget":
        import runpy
        path = (HERE.parents[2] / "lower-bound" / "agent-b" / "2026-12-15-positive-cut-cap" /
                "screen-fixed-coface-budget.py")
        screen = runpy.run_path(str(path))["screen"]
        print(json.dumps(screen(json.loads(args.target.read_text(encoding="utf-8")))))
        return
    if args.command == "double-apex-budget":
        import runpy
        path = (HERE.parents[2] / "lower-bound" / "agent-b" / "2026-12-15-positive-cut-cap" /
                "screen-double-apex-budget.py")
        screen = runpy.run_path(str(path))["screen"]
        print(json.dumps(screen(json.loads(args.target.read_text(encoding="utf-8")))))
        return
    if args.command == "sparse-dual134":
        import runpy
        path = (HERE.parents[2] / "lower-bound" / "agent-b" / "2026-12-15-sparse-dual-receivers" /
                "screen-sparse134.py")
        screen = runpy.run_path(str(path))["screen"]
        print(json.dumps(screen(json.loads(args.target.read_text(encoding="utf-8")))))
        return
    if args.command == "guard-reduction":
        import runpy
        path = (HERE.parents[2] / "lower-bound" / "agent-b" / "2026-12-15-critical-ternary-carriers" /
                "nae-compression.py")
        reduce_packet = runpy.run_path(str(path))["reduce_packet"]
        row = reduce_packet(json.loads(args.target.read_text(encoding="utf-8")))
        row["scope"] = "STRUCTURAL ONLY: certify input split and each exact NAE relation separately"
        print(json.dumps(row))
        return
    if args.command == "linear-hall":
        import runpy
        script = (HERE.parents[2] / "lower-bound" / "agent-b" / "2026-12-15-linear-hall-face-budget" /
                  "screen-linear-hall.py")
        screen = runpy.run_path(str(script))["screen"]
        print(screen(json.loads(args.target.read_text(encoding="utf-8"))))
        return
    if args.command == "independent-nine":
        import subprocess
        import sys
        subprocess.run([sys.executable, str(Path(__file__).with_name("replay_independent_cover.py")),
                        "--target", str(args.target)], check=True)
        return
    if args.command == "degree-nine":
        import degree_nine_gate
        d = json.loads(args.target.read_text())
        boards = json.loads(Path(__file__).with_name("degree-nine-board-words.json").read_text())
        results = [degree_nine_gate.gate(d, base) for base in boards]
        print(json.dumps(next((r for r in results if r != "OUT-OF-SCOPE"), "OUT-OF-SCOPE")))
        return
    if args.command == "common-face":
        import runpy
        script = (HERE.parents[2] / "lower-bound" / "agent-b" / "2026-12-15-joint-face-completion" /
                  "common_face_completion.py")
        complete = runpy.run_path(str(script))["complete"]
        chart = json.loads(args.chart.read_text(encoding="utf-8"))
        print(json.dumps(complete(chart, args.ports, args.profile), separators=(",", ":")))
        return
    if args.command == "dock":
        import docking
        d = json.loads(args.chart.read_text())
        B = set(range(args.prefix))
        if not B <= set(range(d["n"])):
            raise ValueError("board prefix is outside the graph")
        for i, (E, R) in enumerate(zip(d["pages"], d.get("rot", d.get("rotations")), strict=True)):
            E0 = {tuple(z) for z in E if set(z) <= B}
            if len(B) < 3 or len(docking.components(B, E0)) != 1:
                print(f"page {i}: NOT APPLICABLE (connected board on at least three sites required)")
                continue
            s, assignment = docking.check(d["n"], E, B, [[v for v in R[u] if v in B] for u in sorted(B)],
                                          args.limit)
            print(f"page {i}: {s}", assignment if assignment is not None else "")
        return
    if args.command == "find":
        find(args.queue, args.workers)
    rows = saved()
    if len({row["sha256"] for row in rows}) != len(rows):
        raise ValueError("repeated labelled graph")
    print(f"verified {len(rows)} proofs: {dict(Counter(map(check, rows)))}")


if __name__ == "__main__":
    main()
