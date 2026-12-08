"""Recheck literal Paper 10 subgraphs, without a SAT solver or NetworkX."""
import itertools
import json
from pathlib import Path

here = Path(__file__).resolve().parent
for row in json.loads((here / "cores.json").read_text()):
    graph = json.loads((here / row["path"]).read_text())
    edge = lambda pair: tuple(sorted(pair))
    target = {edge(e) for e in graph["target"]}
    assert graph["n"] == row["n"] and len(target) == row["m"]
    assert len(graph["target"]) == len(target)
    bags = row["bags"]
    assert [len(b) for b in bags] == [4, 4, 3, 4, 3]
    labels = list(itertools.chain.from_iterable(bags))
    assert len(set(labels)) == 18 and all(0 <= v < row["n"] for v in labels)
    required = {edge(e) for b in bags for e in itertools.combinations(b, 2)}
    required.update(edge(e) for i, bag in enumerate(bags)
                    for e in itertools.product(bag, bags[(i + 1) % 5]))
    assert required <= target, (row["path"], required - target)
    print(f"{row['path']}: {row['n']}/{row['m']}, {len(required)} obstruction edges replayed")
