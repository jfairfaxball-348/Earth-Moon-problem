"""Independent, standard-library replay of the repair bounds and the annular seam."""
import argparse
import json
import sys
from collections import Counter
from itertools import combinations, product
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT.parent / "tools"))
from check_rotation import check as check_sphere
K = range(9, 17)


def load_board():
    position = json.loads((ROOT / "certificates" / "interaction.json").read_text())["position"]
    n = len(position)
    assert n == 505 and sorted(position) == list(range(n))
    cells = [4 * (u % 4) + position[u] % 4 for u in range(n)]
    pages = [set(), set()]
    for u, v in combinations(range(n), 2):
        if v-u <= 3:
            pages[0].add((u, v))
        if abs(position[v]-position[u]) <= 3:
            pages[1].add((u, v))
    assert len(pages[0]) == len(pages[1]) == 1509 and not pages[0] & pages[1]
    edges = pages[0] | pages[1]
    return position, cells, edges


def lower_bounds(cells, edges):
    pairs = list(combinations(range(16), 2))
    buckets = {p: [] for p in pairs}
    for u, v in sorted(edges):
        buckets[tuple(sorted((cells[u], cells[v])))].append((u, v))
    assert all(buckets.values())

    def edge_bits(sequence):
        return [(1 << u) | (1 << v) for u, v in sequence]

    def extend(used, edge_masks):
        for mask in edge_masks:
            if not used & mask:
                used |= mask
        return used

    pair_bound = {}
    masks = {}
    for pair, sequence in buckets.items():
        reverse_key = sorted(sequence, key=lambda e: (e[1], e[0]))
        orders = [sequence, reversed(sequence), reverse_key, reversed(reverse_key)]
        bound = max(extend(0, edge_bits(order)).bit_count() // 2 for order in orders)
        pair_bound[pair] = min(8, bound)
        masks[pair] = edge_bits(sequence)

    cheap = [pair for pair in pairs if pair_bound[pair] == 6]
    assert Counter(pair_bound.values()) == {6: 4, 7: 15, 8: 101}
    assert cheap == [(3, 15), (4, 7), (6, 10), (10, 14)]
    groups_checked = 0
    for size in range(3, 17):
        threshold = 7 * (size-1) + 3
        for group in combinations(range(16), size):
            used = 0
            for pair in combinations(group, 2):
                used = extend(used, masks[pair])
                if used.bit_count() >= 2 * threshold:
                    break
            assert used.bit_count() >= 2 * threshold, group
            groups_checked += 1
    assert groups_checked == 65399

    # At nine colours and budget 46, the group bounds force three sixes and four sevens.
    sevens = [p for p in pairs if pair_bound[p] == 7]
    equalities = []
    for sixes in combinations(cheap, 3):
        for others in combinations(sevens, 4):
            grouping = sixes + others
            if len({cell for pair in grouping for cell in pair}) == 14:
                equalities.append(set(grouping))
    assert len(equalities) == 1
    return equalities[0]


def check_words(certificate, cells, edges, tight_pairs):
    expected = [47, 39, 32, 25, 18, 12, 6, 0]
    assert set(certificate["colourings"]) == {str(k) for k in K}
    for k, count in zip(K, expected):
        word = certificate["colourings"][str(k)]
        names, edits = word["defaults"], word["edits"]
        assert len(names) == 16 and set(names) == set(range(k))
        colors = [names[c] for c in cells]
        assert len({v for v, _ in edits}) == len(edits) == count
        for v, color in edits:
            assert 0 <= v < len(cells) and 0 <= color < k and colors[v] != color
            colors[v] = color
        assert all(colors[u] != colors[v] for u, v in edges)

    obstruction = certificate["tight_nine"]
    names = obstruction["defaults"]
    assert len(names) == 16 and set(names) == set(range(9))
    assert {p for p in combinations(range(16), 2) if names[p[0]] == names[p[1]]} == tight_pairs
    defaults = [names[c] for c in cells]
    matching = obstruction["matching"]
    used = {v for edge in matching for v in edge}
    assert len(matching) == 46 and len(used) == 92
    assert all(tuple(sorted((u, v))) in edges and defaults[u] == defaults[v] for u, v in matching)
    vertex, fixed = obstruction["vertex"], obstruction["fixed_neighbours"]
    assert not used.intersection(fixed) and [defaults[v] for v in fixed] == list(range(9))
    assert all(tuple(sorted((vertex, v))) in edges for v in fixed)
    deleted = set(obstruction["delete"])
    assert len(deleted) == 46 and deleted <= set(range(len(cells)))
    assert all(u in deleted or v in deleted or defaults[u] != defaults[v] for u, v in edges)


def check_seams(position):
    # Follow the actual stacking faces in a single layer, then relabel for Moon.
    n = len(position)
    faces = set(combinations(range(4), 3))
    for v in range(4, n):
        face = (v-3, v-2, v-1)
        faces.remove(face)
        faces.update((*pair, v) for pair in combinations(face, 2))
    left, right = (0, 1, 3), (2, 4, 5)
    assert left in faces and right in faces and set(left).isdisjoint(right)
    cross = [(a, b) for a in left for b in right if abs(a-b) <= 3]
    assert len(cross) == 6
    annulus_edges = set(combinations(left, 2)) | set(combinations(right, 2))
    annulus_edges.update(tuple(sorted(e)) for e in cross)
    assert annulus_edges == {(u, v) for u, v in combinations(range(6), 2) if v-u <= 3}
    words = [w for w in product(range(4), repeat=6)
             if all(w[u] != w[v] for u, v in annulus_edges)]
    assert len(words) == len({tuple(w[i] for i in left) for w in words}) == 24
    layers = []
    for order in (list(range(n)), sorted(range(n), key=position.__getitem__)):
        seed = {tuple(sorted((u, v))) for i, u in enumerate(order) for v in order[i+1:i+4]}
        seams = {(order[a], n+order[b]) for a, b in cross}
        assert all(tuple(sorted((u, v % n))) in seed for u, v in seams)
        two = seed | {(n+u, n+v) for u, v in seed} | seams
        assert len(two) == 3*(2*n)-6
        layers.append(two)
    assert not layers[0] & layers[1]


def check_attachment(position, cells, certificate):
    source = json.loads((ROOT.parent / "validation" / "sulanke.json").read_text())
    faces = ((0, 2, 3), (0, 1, 5))
    pages = []
    for i, key in enumerate(("edges_part1", "edges_part2")):
        page = set(map(tuple, source[key]))
        pages.append(page)
        rotation = source["rotations"][i]
        check_sphere(11, source[key], rotation)
        # Trace one full facial dart orbit, trying either direction on the triangle.
        a, b, c = faces[i]
        def follows(u, v, w):
            row = rotation[str(v)]
            return row[row.index(u)-1] == w
        def bounds_face(a, b, c):
            return follows(a, b, c) and follows(b, c, a) and follows(c, a, b)
        assert bounds_face(a, b, c) or bounds_face(c, b, a)
    donor = pages[0] | pages[1]
    assert not pages[0] & pages[1]
    assert all(edge in donor for edge in combinations(range(6), 2))
    assert all((a, b) in donor for a in range(6) for b in range(6, 11))
    rim = set(range(6, 11))
    assert all(sum(tuple(sorted((a, b))) in donor for b in rim - {a}) == 2 for a in rim)
    joins = [list(zip((2, 4, 5), faces[0])),
             list(zip([position.index(i) for i in (2, 4, 5)], faces[1]))]
    assert set(joins[0]).isdisjoint(joins[1])
    for row in [*certificate["colourings"].values(), certificate["tight_nine"]]:
        earth, moon = row["attachment"]
        for i, word in enumerate((earth, moon)):
            assert len(word) == 11 and set(word) == set(range(4))
            assert all(word[u] != word[v] for u, v in pages[i])
            assert all(word[v] != (u if i == 0 else position[u]) % 4 for u, v in joins[i])
        names = row["defaults"]
        donor_colors = [names[4*a + b] for a, b in zip(earth, moon)]
        assert all(donor_colors[u] != donor_colors[v] for u, v in donor)
        seed_colors = [names[c] for c in cells]
        for v, color in row.get("edits", []):
            seed_colors[v] = color
        for v in row.get("delete", []):
            seed_colors[v] = None
        assert all(seed_colors[u] != donor_colors[v] for edges in joins for u, v in edges)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--certificate", type=Path, default=HERE / "repairs.json")
    path = parser.parse_args().certificate
    p, cells, edges = load_board()
    certificate = json.loads(path.read_text())
    tight = lower_bounds(cells, edges)
    check_words(certificate, cells, edges, tight)
    check_seams(p)
    check_attachment(p, cells, certificate)
    print("Checked 120 cell pairs, 65,399 larger groups, the unique 46-deletion case, "
          "eight proper colour words and both triangulated seams.")
    print("k = 9..16: exact repair distances 47, 39, 32, 25, 18, 12, 6, 0.")
    print("Verified zero extra edits on the 3-connected nine-chromatic extension.")
