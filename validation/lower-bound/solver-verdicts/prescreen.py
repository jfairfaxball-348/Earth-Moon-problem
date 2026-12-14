"""Find and replay short geometric proofs for graphs still waiting in the solver queue.

    python prescreen.py find QUEUE      add proofs for unsettled entries to prescreen.jsonl.gz
    python prescreen.py verify          replay every proof in prescreen.jsonl.gz
    python prescreen.py satellite QUEUE list what the satellite-capacity screen would close

The finders are the repository's own: `find_link.py`, `find_contacts.py` and the forced-pair
screen. A proof is kept only if the matching checker accepts it on the labelled graph. A graph
without a proof here stays in the queue; a miss says nothing about it.

Satellite capacity. Let B be at least three vertices of a biplanar graph G with n vertices and m
edges, and let c be the number of components of G - B. Then 6n - 12 - m >= 2c - 4|B| + 8. To see
this, complete each page to a triangulation T. Each component of T - B lies in a face of T[B] of
its own, and every edge added to the page accounts for at most one extra face or one merged
component. A plane graph on B has at most 2|B| - 4 faces. For |B| < 3 it has one face, so the bound
is false there and those sets are skipped.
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
# The satellite screen closes nothing until Agent B has confirmed the lemma. Put the repository
# path of that confirmation here to switch the screen on.
SATELLITE_CONFIRMED = None
sys.path[:0] = [str(HERE.parent / "2026-12-11-frontier-links"), str(HERE.parent / "forced-pair-screen")]

import forced_pairs  # noqa: E402
import verify_contacts  # noqa: E402
import verify_links  # noqa: E402


def components(n, edges, removed):
    """The number of components left after deleting the vertices in `removed`."""
    parent = list(range(n))

    def root(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    for a, b in edges:
        if a not in removed and b not in removed:
            parent[root(a)] = root(b)
    return sum(v not in removed and parent[v] == v for v in range(n))


def over_capacity(n, edges, board):
    """Whether the labelled set `board` proves that the graph has no planar split."""
    board = set(board)
    if len(board) < 3 or not board <= set(range(n)):
        return False
    return 6 * n - 12 - len(edges) < 2 * components(n, edges, board) - 4 * len(board) + 8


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
    """Try the declared sets, then the highest-degree vertices. Returns a certificate or None."""
    degree = Counter(v for e in edges for v in e)
    ranked = sorted(range(n), key=lambda v: (-degree[v], v))
    for how, board in [*declared, *(("highest degree", ranked[:size]) for size in range(3, min(n, 41)))]:
        if over_capacity(n, edges, board):
            return {"board": sorted(board), "chosen": how}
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
    if row["method"] == "satellite-capacity" and SATELLITE_CONFIRMED:
        if not over_capacity(n, edges, proof["board"]):
            raise ValueError(f"{row['id']}: the board is within capacity")
        return "satellite-capacity"
    raise ValueError(f"{row['id']}: unknown method")


def search(job):
    import find_contacts
    import find_link

    key, path, declared = job
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    n, edges = data["num_vertices"], sorted(map(tuple, data["edges"]))
    row = {"id": key, "sha256": verify_links.graph_digest(n, edges), "n": n, "edges": edges}
    finders = [("link", find_link.find), ("contacts", find_contacts.find),
               ("forced-pair", lambda *graph: forced_pairs.screen(*graph).get("certificate"))]
    if SATELLITE_CONFIRMED:
        finders.insert(0, ("satellite-capacity", lambda *graph: satellite(*graph, declared)))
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
    boards = read_boards(entries) if SATELLITE_CONFIRMED else {}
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
    commands.add_parser("satellite").add_argument("queue", type=Path)
    args = parser.parse_args()
    if args.command == "satellite":
        entries, closed = waiting(args.queue), 0
        boards = read_boards(entries)
        for entry in entries:
            data = json.loads((args.queue / entry["input"]).read_text(encoding="utf-8"))
            proof = satellite(data["num_vertices"], data["edges"], boards.get(entry["id"], ()))
            if proof:
                closed += 1
                print(entry["id"], json.dumps(proof))
        state = "on" if SATELLITE_CONFIRMED else "off, waiting for Agent B"
        print(f"{closed} of {len(entries)} waiting graphs are over capacity; the screen is {state}")
        return
    if args.command == "find":
        find(args.queue, args.workers)
    rows = saved()
    if len({row["sha256"] for row in rows}) != len(rows):
        raise ValueError("repeated labelled graph")
    print(f"verified {len(rows)} proofs: {dict(Counter(map(check, rows)))}")


if __name__ == "__main__":
    main()
