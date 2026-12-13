"""Replay the labelled geometric obstructions using only the Python standard library."""
import argparse
from collections import Counter
import gzip
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent


def require(condition, message):
    if not condition:
        raise ValueError(message)


def pair(u, v):
    return (min(u, v), max(u, v))


def graph_digest(n, edges):
    data = json.dumps([n, sorted(edges)], separators=(",", ":")).encode("ascii")
    return sha256(data).hexdigest()


def forbidden(vertices, edges):
    """Check literal containment of K9 or a seven-clique joined to three sites."""
    def is_clique(subset):
        return all(pair(u, v) in edges for u, v in combinations(subset, 2))

    if any(is_clique(q) for q in combinations(vertices, 9)):
        return True
    for q in combinations(vertices, 7):
        if is_clique(q):
            common = [v for v in vertices - set(q) if all(pair(v, u) in edges for u in q)]
            if len(common) >= 3:
                return True
    return False


def restricted(edges, vertices):
    return {(u, v) for u, v in edges if u in vertices and v in vertices}


def check_reduction(n, edges, proof):
    if "small" in proof:
        return small(n, edges, proof["small"])
    if "density" in proof:
        sites = set(proof["density"])
        require(len(sites) >= 3 and sites <= set(range(n)), "invalid Euler support")
        require(len(restricted(edges, sites)) > 6*len(sites) - 12, "invalid Euler obstruction")
        return "density"
    a, b = proof["ends"]
    removed = set(proof["removed"])
    labels = set(range(n))
    require(a != b and {a, b} <= labels and pair(a, b) not in edges, "invalid fold endpoints")
    require(len(removed) == 7 and removed <= labels - {a, b}, "invalid protected clique")
    require(all(pair(u, v) in edges for u, v in combinations(removed, 2)), "incomplete clique")
    require(all(pair(u, v) in edges for u in (a, b) for v in removed), "unprotected pair")
    retained = sorted(labels - removed - {b})
    image = {u: i for i, u in enumerate(retained)}
    image[b] = image[a]
    quotient = {pair(image[u], image[v]) for u, v in edges if u in image and v in image}
    check_reduction(len(retained), quotient, proof["child"])
    return "fold"


def verify_case(row):
    n = row["n"]
    edges = set(map(tuple, row["edges"]))
    require(len(edges) == len(row["edges"]) and all(0 <= u < v < n for u, v in edges),
            "invalid labelled input")
    require(graph_digest(n, edges) == row["sha256"], "graph digest differs")
    proof = row["proof"]
    if "ends" in proof:
        return check_reduction(n, edges, proof)
    return small(n, edges, proof)


def small(n, edges, proof):
    if "direct" in proof:
        sites = set(proof["direct"])
        require(sites <= set(range(n)) and forbidden(sites, edges), "invalid direct obstruction")
        return "direct"

    root = proof["root"]
    side = set(proof["side"])
    missing = set(proof["missing"])
    require(0 <= root < n and side <= set(range(n)) - {root}, "invalid left side")
    require(missing and missing <= side, "invalid completion set")
    new_edges = {pair(root, c) for c in missing}
    require(not new_edges & edges, "a claimed missing edge is present")
    left = restricted(edges, side | {root}) | new_edges
    require(forbidden(side | {root}, left), "completed side lacks a forbidden subgraph")
    require({int(c) for c in proof["branches"]} == missing, "missing identification case")
    for label, raw in proof["branches"].items():
        c = int(label)
        outside = set(raw)
        require(outside <= set(range(n)) - side - {root}, "two certificate sides overlap")
        # Use the label 'root' for the vertex obtained by identifying root and c.
        quotient = restricted(edges, outside)
        quotient.update(pair(root, v) for v in outside
                        if pair(root, v) in edges or pair(c, v) in edges)
        require(forbidden(outside | {root}, quotient), "invalid identification obstruction")
    return "link"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--queue", type=Path, help="also compare the original labelled queue inputs")
    args = parser.parse_args()
    counts = Counter()
    seen = set()
    for name in ["obstructions.jsonl.gz", "exterior-folds.jsonl.gz"]:
        with gzip.open(HERE / name, "rt", encoding="ascii") as archive:
            rows = archive.readlines()
        for line in rows:
            row = json.loads(line)
            try:
                require(row["sha256"] not in seen, "repeated labelled input")
                seen.add(row["sha256"])
                if args.queue:
                    path = args.queue / "inputs" / (row["id"] + ".json")
                    source = json.loads(path.read_text(encoding="utf-8"))
                    require(graph_digest(source["num_vertices"], source["edges"]) == row["sha256"],
                            "queue input differs")
                counts[verify_case(row)] += 1
            except ValueError as error:
                raise ValueError(f"{row['id']}: {error}") from error
    require(counts == {"link": 357, "direct": 19, "fold": 43}, "incomplete certificate collection")
    print(f"Verified {sum(counts.values())} labelled inputs: {dict(counts)}")


if __name__ == "__main__":
    main()
