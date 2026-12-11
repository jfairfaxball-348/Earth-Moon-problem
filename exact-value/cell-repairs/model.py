"""The 505-vertex board, in the original labels. Only the Python stdlib is needed."""
import argparse
import json
from itertools import combinations
from pathlib import Path

N = 505
CELLS = 16
PAIRS = list(combinations(range(CELLS), 2))


def board():
    position = []
    for v in range(N):
        q, t = divmod(v, 5)
        position.append(5 * ((17*q + 11*t + 3*t*t) % 101) + t)
    cell = [4 * (v % 4) + p % 4 for v, p in enumerate(position)]
    orders = (range(N), sorted(range(N), key=position.__getitem__))
    pages = []
    for order in orders:
        pages.append({tuple(sorted((u, v))) for i, u in enumerate(order)
                      for v in order[i+1:i+4]})
    buckets = {pair: [] for pair in PAIRS}
    for u, v in sorted(pages[0] | pages[1]):
        buckets[tuple(sorted((cell[u], cell[v])))].append((u, v))
    return position, cell, pages, buckets


def family(copies, with_sulanke):
    if copies < 1:
        raise ValueError("At least one copy is required")
    position, _, seed_pages, _ = board()
    orders = [range(N), sorted(range(N), key=position.__getitem__)]
    pages = [set(), set()]
    for index, (seed, order) in enumerate(zip(seed_pages, orders)):
        page = pages[index]
        for j in range(copies):
            offset = j*N
            page.update((offset+u, offset+v) for u, v in seed)
            if j+1 < copies:
                page.update((offset+order[a], offset+N+order[b])
                            for a in (0, 1, 3) for b in (2, 4, 5) if abs(a-b) <= 3)
    n = copies*N
    if with_sulanke:
        source = Path(__file__).resolve().parents[2] / "validation" / "sulanke.json"
        donor = json.loads(source.read_text())
        for i, (key, face) in enumerate([("edges_part1", (0, 2, 3)), ("edges_part2", (0, 1, 5))]):
            pages[i].update((n+u, n+v) for u, v in donor[key])
            pages[i].update((orders[i][a], n+b) for a, b in zip((2, 4, 5), face))
        n += donor["num_vertices"]
    return {"num_vertices": n, "edges_part1": sorted(pages[0]), "edges_part2": sorted(pages[1])}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate the two labelled planar layers.")
    parser.add_argument("--copies", type=int, required=True)
    parser.add_argument("--with-sulanke", action="store_true")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if args.copies < 1:
        parser.error("--copies must be positive")
    args.out.write_text(json.dumps(family(args.copies, args.with_sulanke)) + "\n", encoding="utf-8")
