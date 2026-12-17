"""Stdlib replay of the graph, both rotations and all possible omissions."""
from collections import Counter
from itertools import combinations
import json
from math import factorial
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
from check_rotation import check  # noqa: E402


def graph():
    edges = set(combinations(range(8), 2))
    for h, ports in [(8, {0, 1, 2, 5, 6}), (19, {0, 1, 3, 5, 6})]:
        guards = [h+i for i in [0, 2, 5, 6, 7, 8]]
        rim = [h+i for i in [1, 4, 3, 9, 10]]
        edges.update(combinations(guards, 2))
        edges.remove((h, h+2))
        edges.update(tuple(sorted((u, v))) for u, v in zip(rim, rim[1:]+rim[:1]))
        edges.update(tuple(sorted((u, v))) for u in guards for v in rim)
        edges.update((i, h if i in ports else h+2) for i in range(8))
    return edges


def rotation_components(page, rot):
    reached = set()
    faces = []
    assert len(rot) == 30
    assert all(all(0 <= w < 30 for w in row) for row in rot)
    darts = [(v, w) for v, row in enumerate(rot) for w in row]
    assert Counter(darts) == Counter((v, w) for a, b in page for v, w in ((a, b), (b, a)))
    for root in range(30):
        if root in reached:
            continue
        seen = {root}
        stack = [root]
        while stack:
            v = stack.pop()
            for w in rot[v]:
                if w not in seen:
                    seen.add(w)
                    stack.append(w)
        assert not reached & seen
        reached.update(seen)
        ren = {x: i for i, x in enumerate(sorted(seen))}
        order = {str(i): [ren[w] for w in rot[x]] for x, i in ren.items()}
        edges = [(ren[a], ren[b]) for a, b in page if a in seen]
        faces.append(check(len(seen), edges, order)["faces"])
    return faces


def projection(edges, h, omitted):
    """Fix all remaining clique colours by symmetry. Enumerate one copy."""
    core = [v for v in range(8) if v != omitted]
    part = set(range(h, h+11))
    colours = dict(zip(core, range(len(core))))
    available = {v: set(range(8)) for v in part}
    neigh = {v: set() for v in part}
    for a, b in edges:
        for u, v in ((a, b), (b, a)):
            if u in part:
                if v in part:
                    neigh[u].add(v)
                elif v in colours:
                    available[u].discard(colours[v])
    counts = Counter()

    def visit(todo):
        if not todo:
            counts[colours[h], colours[h+2]] += 1
            return
        choices = {u: available[u] - {colours[w] for w in neigh[u] if w in colours}
                   for u in todo}
        v = min(todo, key=lambda u: (len(choices[u]), u))
        for c in choices[v]:
            colours[v] = c
            visit(todo - {v})
            del colours[v]
    visit(part)
    return counts


def main():
    info = json.loads((HERE / "attainment.json").read_text(encoding="utf8"))
    edges = graph()
    assert info["n"] == 30 and len(edges) == 142
    pages = [list(map(tuple, info[key])) for key in ("E1", "E2")]
    assert sorted(pages[0]+pages[1]) == sorted(edges)
    faces = [rotation_components(page, rot) for page, rot in zip(pages, info["rotations"])]
    assert len(faces) == 2
    word = info["coloring"]
    assert len(word) == 30 and set(word) == set(range(9))
    assert all(word[u] != word[v] for u, v in edges)
    print("Order 30, edges 142, proper nine-colouring")
    print("Page sizes", list(map(len, pages)), "faces per component", faces)
    # A full K8 together with either intact copy is impossible. This
    # handles no deletion as well as a deletion outside the K8.
    for h in (8, 19):
        assert not projection(edges, h, None)
    print("Eight colours impossible with the full K8 and either copy")
    for x in range(8):
        for h in (8, 19):
            assert projection(edges, h, x) == Counter({(7, 7): 25200})
        neighbours = [v if u == x else u for u, v in edges if x in (u, v)]
        assert sorted(v for v in neighbours if v < 8) == [v for v in range(8) if v != x]
        assert sum(v in (8, 10, 19, 21) for v in neighbours) == 2
        assert len(neighbours) == 9
    print("All possible omissions", list(range(8)), "all degree nine")
    print("With the other seven colours fixed, each copy has 25200 assignments")
    print("Eight-colourings per omission", factorial(8)*25200**2)
    print("Reachable sites from every such colouring", 8)


if __name__ == "__main__":
    main()
