"""Find and replay short geometric proofs for graphs still waiting in the solver queue.

    python prescreen.py find QUEUE      add proofs for unsettled entries to prescreen.jsonl.gz
    python prescreen.py verify          replay every proof in prescreen.jsonl.gz

The finders are the repository's own: `find_link.py`, `find_contacts.py` and the forced-pair
screen, together with satellite capacity. A proof is kept only if the matching checker accepts it on the labelled graph. A graph
without a proof here stays in the queue; a miss says nothing about it.
"""

import argparse
from collections import Counter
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
    if row["method"] == "satellite-capacity":
        ledger = satellite_capacity.verify(n, sorted(edges), proof)
        return f"satellite-capacity {ledger['slack']}<{ledger['required_slack']}"
    if row["method"] == "forced-pair":
        forced_pairs.verify(n, edges, proof)
        return "forced-pair " + proof["rule"]
    raise ValueError(f"{row['id']}: unknown method")


def search(job):
    import find_contacts
    import find_link

    key, path = job
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    n, edges = data["num_vertices"], sorted(map(tuple, data["edges"]))
    row = {"id": key, "sha256": verify_links.graph_digest(n, edges), "n": n, "edges": edges}
    hint = range(data["body_n"]) if isinstance(data.get("body_n"), int) else None
    for method, finder in (("satellite-capacity", lambda *graph: satellite_capacity.find(*graph, hint=hint)),
                           ("link", find_link.find), ("contacts", find_contacts.find),
                           ("forced-pair", lambda *graph: forced_pairs.screen(*graph).get("certificate"))):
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


def find(queue, workers):
    rows = saved()
    done = {row["sha256"] for row in rows}
    entries = json.loads((queue / "queue.json").read_text(encoding="utf-8"))["entries"]
    verdicts = {row["id"]: row["verdict"] for row in
                json.loads((queue / "queue-status.json").read_text(encoding="utf-8"))["entries"]}
    work = [(e["id"], str(queue / e["input"])) for e in entries if "settled" not in e
            and verdicts[e["id"]] in {"PENDING", "UNKNOWN", "ERROR"} and e["labelled_sha256"] not in done]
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
    dock = commands.add_parser("dock", help="screen a fixed page chart, not the underlying graph")
    dock.add_argument("chart", type=Path)
    dock.add_argument("--prefix", type=int, required=True)
    dock.add_argument("--limit", type=int, default=100000)
    args = parser.parse_args()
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
