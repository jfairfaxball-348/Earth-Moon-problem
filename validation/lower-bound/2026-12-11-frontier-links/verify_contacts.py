"""Independent replay of dense-support obstructions on original labels."""
import argparse
from collections import Counter
import gzip
import json
from pathlib import Path

from verify_links import HERE, graph_digest, pair, require, restricted


def check_contact(n, edges, proof):
    if "density" in proof:
        s = set(proof["density"])
        require(s <= set(range(n)) and len(s) >= 3 and len(restricted(edges, s)) > 6*len(s) - 12,
                "bad Euler support")
        return "Euler"
    s = set(proof["s"])
    slack = 6*len(s) - 12 - len(restricted(edges, s))
    require(s <= set(range(n)) and len(s) >= 6 and 0 <= slack <= 4 and proof["cliques"],
            "bad dense support")
    possible = set(s)
    for labels in proof["cliques"]:
        q = set(labels)
        require(q <= set(range(n)) and len(q) == 8 and len(restricted(edges, q)) == 28,
                "incomplete eight-clique")
        rows = [{u for u in s - q if pair(u, v) in edges} for v in q]
        require(all(rows), "incomplete contacts")
        if slack <= 2:
            require(slack + len(s & q) <= 2, "connectivity after deletion unproved")
        else:
            require(not s & q, "isolate argument requires disjointness")
            possible &= {u for row in rows if len(row) == 1 for u in row}
    if slack >= 3:
        require(not possible, "common isolate still possible")
        return "isolate"
    return "connected"


def check_tail():
    folder = HERE.parents[2] / "lower-bound/agent-b/2026-12-12-hybrid-repaired-hub-seam"
    data = json.loads((folder / "shadowed-tails.json").read_text(encoding="utf-8"))
    edges = {pair(u, v) for u, v in data["edges"]}
    require(data["n"] == 91 and len(edges) == len(data["edges"]) == 521 and
            all(0 <= u < v < 91 for u, v in edges), "wrong shadow target")
    s = {12, 90, *range(19, 29)}
    q = {89, 90, 80, 81, 82, 84, 85, 86}
    require(len(restricted(edges, s)) == 59 and len(s | q) == 19 and
            len(restricted(edges, s | q)) == 94, "wrong induced support")
    require(check_contact(91, edges, {"s": sorted(s), "cliques": [sorted(q)]}) == "connected",
            "tail obstruction differs")
    require(all(pair(12, v) in edges for v in q - {89} if v != 90) and (20, 89) in edges,
            "tail contacts differ")
    print("B 91/521 excluded by the induced 19/94 subgraph")


def archive_digests():
    seen = {json.loads(line)["sha256"] for name in ("obstructions.jsonl.gz", "exterior-folds.jsonl.gz")
            for line in gzip.open(HERE / name)}
    seen.update(r["sha256"] for r in json.loads(gzip.decompress((HERE / "component-inputs.json.gz").read_bytes())))
    require(len(seen) == 421, "wrong starting set")
    return seen


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--queue", type=Path)
    parser.add_argument("--tail", action="store_true", help="also read the original 91-vertex source")
    args = parser.parse_args()
    seen = archive_digests()
    counts = Counter()
    with gzip.open(HERE / "contacts.jsonl.gz", "rt", encoding="ascii") as handle:
        for line in handle:
            row = json.loads(line)
            n = row["n"]
            edges = set(map(tuple, row["edges"]))
            require(len(edges) == len(row["edges"]) and all(0 <= u < v < n for u, v in edges),
                    "invalid graph")
            digest = graph_digest(n, edges)
            require(digest == row["sha256"] and digest not in seen, "repeated or changed graph")
            seen.add(digest)
            if args.queue:
                path = args.queue / "inputs" / (row["id"] + ".json")
                d = json.loads(path.read_text(encoding="utf-8"))
                require(d["num_vertices"] == n and d["edges"] == row["edges"], "changed source")
            counts[check_contact(n, edges, row["proof"])] += 1
    require(counts == {"Euler": 16, "connected": 227, "isolate": 52} and len(seen) == 716,
            "coverage differs")
    print(f"Verified {sum(counts.values())} additional labelled inputs: {dict(counts)}")
    if args.tail:
        check_tail()


if __name__ == "__main__":
    main()
