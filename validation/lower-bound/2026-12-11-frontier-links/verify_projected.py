"""Replay sequences of separate planar contractions with a common label map."""
import argparse
from collections import Counter
import gzip
import json
from pathlib import Path

from verify_contacts import archive_digests, check_contact
from verify_links import HERE, graph_digest, pair, require, restricted, small


def project(n, edges, step):
    merged = set()
    for part in step:
        s = set(part["support"])
        omitted = set(part["omit"])
        require(omitted <= s <= set(range(n)) and len(s) >= 6, "bad support")
        deficit = 6*len(s) - 12 - len(restricted(edges, s))
        require(0 <= deficit <= 2-len(omitted), "insufficient connectivity")
        piece = s - omitted
        require(not merged or piece & merged, "union may be disconnected")
        merged.update(piece)
    require(len(merged) >= 2, "trivial projection")
    # Keep the least label of the branch set, then renumber in increasing order.
    keep = sorted((set(range(n)) - merged) | {min(merged)})
    labels = {v: i for i, v in enumerate(keep)}
    for v in merged:
        labels[v] = labels[min(merged)]
    quotient = {pair(labels[u], labels[v]) for u, v in edges if labels[u] != labels[v]}
    return len(keep), quotient


def check(row):
    n = row["n"]
    edges = set(map(tuple, row["edges"]))
    require(len(edges) == len(row["edges"]) and all(0 <= u < v < n for u, v in edges)
            and graph_digest(n, edges) == row["sha256"], "invalid labelled graph")
    proof = row["proof"]
    require(proof["steps"], "expected at least one step")
    for step in proof["steps"]:
        n, edges = project(n, edges, step)
    if "link" in proof:
        return small(n, edges, proof["link"])
    return check_contact(n, edges, proof["end"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--queue", type=Path)
    args = parser.parse_args()
    seen = archive_digests()
    with gzip.open(HERE / "contacts.jsonl.gz", "rt", encoding="ascii") as handle:
        seen.update(json.loads(line)["sha256"] for line in handle)
    require(len(seen) == 716, "wrong starting set")
    counts, depth = Counter(), Counter()
    with gzip.open(HERE / "projected.jsonl.gz", "rt", encoding="ascii") as handle:
        for line in handle:
            row = json.loads(line)
            require(row["sha256"] not in seen, "duplicate")
            seen.add(row["sha256"])
            if args.queue:
                path = args.queue / "inputs" / (row["id"] + ".json")
                data = json.loads(path.read_text(encoding="utf-8"))
                require(data["num_vertices"] == row["n"] and data["edges"] == row["edges"],
                        "queue input differs")
            counts[check(row)] += 1
            depth[len(row["proof"]["steps"])] += 1
    require(counts == {"connected": 36, "isolate": 9, "Euler": 5, "link": 3} and
            depth == {1: 40, 2: 8, 3: 4, 4: 1} and len(seen) == 769, "coverage differs")
    print(f"Verified {sum(counts.values())} projections: {dict(counts)}, archive total {len(seen)}")


if __name__ == "__main__":
    main()
