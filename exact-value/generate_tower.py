"""Materialize a labelled finite member of the rooted family W_j."""
import argparse
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def tower(depth, body):
    if depth < 0:
        raise ValueError("depth must be nonnegative")
    n = (19**(depth + 1) - 1) // 18
    internal = (n - 1) // 19
    pages = [[], []]
    rotations = [{str(v): [] for v in range(n)} for _ in pages]
    colors = [None] * n
    colors[0] = body["coloring"][0]
    for root in range(internal):
        labels = [root] + [19*root + v for v in range(1, 20)]
        old, new = body["coloring"][0], colors[root]
        rename = {old: new, new: old}
        for v, color in enumerate(body["coloring"]):
            colors[labels[v]] = rename.get(color, color)
        for sheet, key in enumerate(("edges_part1", "edges_part2")):
            for u, v in body[key]:
                pages[sheet].append([labels[u], labels[v]])
            for v, row in body["rotations"][sheet].items():
                rotations[sheet][str(labels[int(v)])].extend(labels[u] for u in row)
    return {"num_vertices": n, "root": 0, "depth": depth, "edges_part1": pages[0],
            "edges_part2": pages[1], "rotations": rotations, "coloring": colors}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--depth", type=int, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if args.depth < 0:
        parser.error("--depth must be nonnegative")
    body = json.loads((HERE / "certificates" / "root.json").read_text())
    result = tower(args.depth, body)
    args.out.write_text(json.dumps(result, separators=(",", ":")) + "\n", encoding="utf-8")
    print("W_%d: %d vertices" % (args.depth, result["num_vertices"]))
