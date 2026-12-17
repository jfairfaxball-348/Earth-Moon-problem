"""Build the two planar embeddings of ATTAINMENT.md with NetworkX."""
from itertools import combinations
import json
from pathlib import Path

import networkx as nx


HERE = Path(__file__).resolve().parent
SOURCE = (HERE.parents[1] / "research/ai-agent-b/2026-12-07-draw-the-four-hole-cell"
          / "grouped-82-478.json")
RED = {(2, 4), (2, 5), (2, 6), (2, 7), (3, 5),
       (3, 6), (3, 7), (4, 6), (4, 7), (5, 7)}
SETS = [(0, 1, 2, 5, 6), (0, 1, 3, 5, 6)]


def main():
    tile = json.loads(SOURCE.read_text(encoding="utf8"))["tile"]
    pages = [set(combinations(range(8), 2)) - RED, set(RED)]
    for h, part in zip((8, 19), SETS):
        for i, page in enumerate(pages, 1):
            page.update((a+h, b+h) for a, b in tile[f"edges_part{i}"] if b < 11)
        pages[1].update((i, h if i in part else h+2) for i in range(8))

    data = {"n": 30}
    rotations = []
    for j, page in enumerate(pages, 1):
        g = nx.empty_graph(30)
        g.add_edges_from(sorted(page))
        ok, emb = nx.check_planarity(g)
        if not ok:
            raise ValueError("Nonplanar page")
        emb.check_structure()
        data[f"E{j}"] = sorted(page)
        rotations.append([list(emb.neighbors_cw_order(i)) for i in range(30)])
    data["rotations"] = rotations
    data["coloring"] = list(range(1, 9)) + [0, 5, 0, 5, 6, 1, 2, 3, 4, 6, 7]*2
    target = HERE / "attainment.json"
    target.write_text(json.dumps(data, separators=(",", ":")) + "\n",
                      encoding="utf8", newline="\n")
    print("Wrote", target.name, [len(page) for page in pages])


if __name__ == "__main__":
    main()
