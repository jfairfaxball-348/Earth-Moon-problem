"""Replay the fixed-rotation and fixed-edge-partition searches on B's bodies."""

import itertools as it
import json
from collections import Counter
from functools import lru_cache
from pathlib import Path

import networkx as nx

HERE = Path(__file__).resolve().parent
RESEARCH = HERE.parent.parent
B_SOURCE = (
    RESEARCH / "ai-agent-b"
    / "2026-12-08-replace-the-closed-odd-bodies-with-verified-seventeen-vertex-sources"
    / "literal-owned-seventeen-vertex-bodies.json"
)
BODY = set(range(17))
ROOTS = (17, 18)


def edge(u, v):
    return tuple(sorted((u, v)))


def edges(rows):
    result = {tuple(row) for row in rows}
    assert len(result) == len(rows) and all(u < v for u, v in result)
    return result


def graph(vertices, links):
    g = nx.Graph()
    g.add_nodes_from(sorted(vertices))
    g.add_edges_from(sorted(links))
    return g


def faces(rotation, links):
    darts = {(u, v) for u, nbr in enumerate(rotation) for v in nbr}
    assert len(darts) == sum(map(len, rotation))
    assert darts == {(a, b) for u, v in links for a, b in [(u, v), (v, u)]}
    unseen = set(darts)
    result = []
    while unseen:
        start = dart = min(unseen)
        walk = []
        while dart in unseen:
            unseen.remove(dart)
            u, v = dart
            walk.append(u)
            nbr = rotation[v]
            dart = (v, nbr[(nbr.index(u) + 1) % len(nbr)])
        assert dart == start
        result.append(tuple(walk))
    components = nx.number_connected_components(graph(range(len(rotation)), links))
    assert len(rotation) - len(links) + len(result) + sum(not n for n in rotation) == 2 * components
    return result


def reproducible_embedding(vertices, links):
    ok, embedding = nx.check_planarity(graph(vertices, links))
    return [list(embedding.neighbors_cw_order(v)) for v in sorted(vertices)] if ok else None


def check_word(word, n, links, k):
    assert len(word) == n and set(word) == set(range(k))
    assert all(word[u] != word[v] for u, v in links)


def bitset(items):
    return sum(1 << v for v in set(items))


def bits(mask):
    while mask:
        low = mask & -mask
        yield low.bit_length() - 1
        mask ^= low


class Palettes:
    """Test which one or two colour classes can occur together."""

    def __init__(self, body):
        assert all(any(e in body for e in it.combinations(t, 2)) for t in it.combinations(sorted(BODY), 3))
        self.complement = set(it.combinations(sorted(BODY), 2)) - body
        self.adjacency = [bitset(v for v in BODY - {u} if edge(u, v) in self.complement) for u in sorted(BODY)]
        self.all = bitset(BODY)
        self.perfect = lru_cache(maxsize=None)(self.perfect)
        self.allowed = lru_cache(maxsize=None)(self.allowed)
        self.singleton = [(s,) for s in sorted(BODY) if self.perfect(self.all ^ (1 << s))]
        self.pairs = [
            p for p in sorted(self.complement)
            if any(s[0] not in p and self.perfect(self.all ^ bitset((*p, *s))) for s in self.singleton)
        ]
        self.classes = self.singleton + self.pairs
        self.masks = list(map(bitset, self.classes))
        self.singletons_mask = (1 << len(self.singleton)) - 1
        self.compatible = [
            bitset(j for j, b in enumerate(self.masks) if self.together(a, b))
            for a in self.masks
        ]
        comp = graph(BODY, self.complement)
        assert all(
            (tuple([s]) in self.singleton)
            == (len(nx.max_weight_matching(comp.subgraph(BODY - {s}), maxcardinality=True)) == 8)
            for s in BODY
        )
        assert all(
            (p in self.pairs)
            == (len(nx.max_weight_matching(comp.subgraph(BODY - set(p)), maxcardinality=True)) == 7)
            for p in self.complement
        )

    def perfect(self, remaining):
        if remaining == 0:
            return True
        v = next(bits(remaining))
        rest = remaining ^ (1 << v)
        return any(self.perfect(rest ^ (1 << w)) for w in bits(rest & self.adjacency[v]))

    def together(self, a, b):
        if a & b or (a | b).bit_count() == 2:
            return False
        rest = self.all ^ (a | b)
        if rest.bit_count() % 2 == 0:
            return self.perfect(rest)
        return any(self.perfect(rest ^ (1 << s)) for s in bits(rest))

    def allowed(self, nbrs):
        return bitset(i for i, c in enumerate(self.masks) if not c & nbrs)

    def distinct(self, left, right):
        return any(self.compatible[i] & right for i in bits(left))

    def enumerate_partitions(self):
        """Independent literal replay of the compatibility matrix."""
        class_index = {mask: i for i, mask in enumerate(self.masks)}
        rows = [0] * len(class_index)
        seen = 0
        partitions = 0

        def visit(remaining, classes):
            nonlocal seen, partitions
            if remaining == 0:
                partitions += 1
                indices = [class_index[cls] for cls in classes]
                present = bitset(indices)
                seen |= present
                for i in indices:
                    rows[i] |= present ^ (1 << i)
                return
            u = next(bits(remaining))
            rest = remaining ^ (1 << u)
            for v in bits(rest & self.adjacency[u]):
                visit(rest ^ (1 << v), classes + [(1 << u) | (1 << v)])

        for v in sorted(BODY):
            visit(self.all ^ (1 << v), [1 << v])
        assert seen == (1 << len(class_index)) - 1
        assert rows == self.compatible
        return partitions


    def word(self, common):
        chosen = self.classes[common]
        rest = self.all ^ self.masks[common]
        classes = [chosen]
        if rest.bit_count() % 2:
            s = next(v for v in bits(rest) if self.perfect(rest ^ (1 << v)))
            classes.append((s,))
            rest ^= 1 << s
        while rest:
            u = next(bits(rest))
            rest ^= 1 << u
            v = next(x for x in bits(rest & self.adjacency[u]) if self.perfect(rest ^ (1 << x)))
            classes.append((u, v))
            rest ^= 1 << v
        word = [None] * 17
        for color, group in enumerate(classes):
            for v in group:
                word[v] = color
        return word + [0, 0]


def audit_body(source):
    body = edges(source["edges"])
    pages = [edges(source[f"edges_part{i}"]) for i in (1, 2)]
    assert pages[0] | pages[1] == body and not pages[0] & pages[1]
    rotations = source["rotations"]
    boundaries = [faces(r, p) for r, p in zip(rotations, pages)]
    assert all(nx.is_planar(graph(BODY, p)) for p in pages)
    assert all(nx.is_connected(graph(BODY, p)) for p in pages)
    assert len(source["source_labels"]) == len(set(source["source_labels"])) == 17
    check_word(source["nine"], 17, body, 9)
    return body, pages, boundaries


def individual_choices(boundaries, palettes):
    """Maximal neighbour masks after fixing one attainable shared class.

    Any equal-coloured pair of roots in a nine-word misses a common class.
    Its neighbourhood is contained in the face union minus that class.
    """
    by_class = [dict() for _ in palettes.classes]
    base = Counter()
    for a, b in it.product(*[list(enumerate(page)) for page in boundaries]):
        i, walk_a = a
        j, walk_b = b
        union = bitset(walk_a) | bitset(walk_b)
        base["face_pairs"] += 1
        if union.bit_count() < 8:
            continue
        base["face_pairs_with_at_least_8_contacts"] += 1
        for c, group in enumerate(palettes.masks):
            nbrs = union & ~group
            if nbrs.bit_count() < 8:
                continue
            by_class[c].setdefault(nbrs, []).append((i, j))
            base["eligible_face_pair_and_common_class"] += 1
    return by_class, base


def face_vertex_candidates(page, minimum):
    """Superset of all qualifying facial vertex sets, from directed walks."""
    maximum = 48 - len(page)  # Euler deficit plus the minimum face length 3.
    g = graph(BODY, page)
    assert nx.is_connected(g) and len(g) > 2
    found = set()

    def visit(start, path, used, seen):
        if len(path) > maximum:
            return
        current = path[-1]
        previous = path[-2] if len(path) > 1 else None
        for v in g[current]:
            if v < start or (v == previous and len(g[current]) > 1) or (current, v) in used:
                continue
            if v == start and seen.bit_count() >= minimum:
                if len(path) > 1 and (current != path[1] or len(g[start]) == 1):
                    found.add(seen)
            if len(path) < maximum:
                visit(start, path + [v], used | {(current, v)}, seen | (1 << v))

    if maximum >= minimum:
        for start in sorted(g):
            visit(start, [start], set(), 1 << start)
    return found


def cofacial_sets(page, minimum):
    # A star is planar iff all its neighbours occur on a common face in
    # some embedding of the body page. Test larger sets first.
    possible = face_vertex_candidates(page, minimum)
    maximal = []
    probes = 0
    g = graph(BODY, page)
    g.add_node(ROOTS[0])
    for mask in sorted(possible, key=lambda n: (-n.bit_count(), n)):
        if any(mask & ~known == 0 for known in maximal):
            continue
        nbrs = [(ROOTS[0], u) for u in bits(mask)]
        g.add_edges_from(nbrs)
        probes += 1
        if nx.is_planar(g):
            maximal.append(mask)
        g.remove_edges_from(nbrs)
    return [tuple(bits(m)) for m in maximal], {
        "walk_vertex_sets": len(possible), "planarity_probes": probes,
        "maximal_cofacial_sets": len(maximal),
    }


def colour_scan(boundaries, palettes):
    by_class, count = individual_choices(boundaries, palettes)
    leads = []
    for common, candidates in enumerate(by_class):
        viable = [
            nbrs for nbrs in sorted(candidates)
            if not palettes.compatible[common] & palettes.allowed(nbrs)
        ]
        count["root_masks_compatible_with_common_class"] += len(viable)
        for a, b in it.combinations_with_replacement(viable, 2):
            count["joint_colour_tests_after_common_class_filter"] += 1
            left, right = palettes.allowed(a), palettes.allowed(b)
            if left == right == 1 << common and left & palettes.singletons_mask:
                count["sufficient_singleton_tests_pass"] += 1
            if not palettes.distinct(left, right):
                count["exact_tests_pass"] += 1
                leads.append((common, a, b))
    return by_class, dict(sorted(count.items())), leads


def saturation_candidates(body, palettes):
    cap = 6 * 19 - 12 - len(body)  # Total degree budget for the two roots.
    stats = Counter()
    masks = [
        bitset(group) for degree in range(8, cap - 8 + 1)
        for group in it.combinations(sorted(BODY), degree)
    ]
    pairs = set()
    for common, group in enumerate(palettes.masks):
        eligible = [
            mask for mask in masks if not mask & group
            and not palettes.allowed(mask) & palettes.compatible[common]
        ]
        stats["common_class_and_root_masks"] += len(eligible)
        for a, b in it.combinations_with_replacement(eligible, 2):
            if a.bit_count() + b.bit_count() > cap:
                continue
            stats["euler_feasible_pair_and_common_class"] += 1
            if not palettes.distinct(palettes.allowed(a), palettes.allowed(b)):
                pairs.add(tuple(sorted((a, b))))
    candidates = []
    for i, (a, b) in enumerate(sorted(pairs)):
        common = list(bits(palettes.allowed(a) & palettes.allowed(b)))
        assert common
        links = body | {edge(v, r) for mask, r in zip((a, b), ROOTS) for v in bits(mask)}
        word = palettes.word(common[0])
        check_word(word, 19, links, 9)
        assert word[17] == word[18]
        candidates.append({
            "id": i, "n": 19, "roots": ROOTS, "edges": sorted(links),
            "neighbours": [list(bits(a)), list(bits(b))],
            "common_classes": [palettes.classes[c] for c in common], "nine": word,
        })
    return candidates, dict(sorted(stats.items()))


def scan_body(source):
    body, pages, boundaries = audit_body(source)
    palettes = Palettes(body)
    fixed = colour_scan(boundaries, palettes)
    print(source["name"], "fixed rotation", fixed[1], flush=True)
    possible = [
        cofacial_sets(p, 8 - (48 - len(other)))
        for p, other in [pages, pages[::-1]]
    ]
    reembed = colour_scan([p[0] for p in possible], palettes)
    print(source["name"], "re-embed", [p[1] for p in possible], reembed[1], flush=True)
    assert not fixed[2] and not reembed[2]
    candidates, stats = saturation_candidates(body, palettes)
    result = {
        "source": source["name"], "source_labels": source["source_labels"],
        "source_pages": [sorted(p) for p in pages], "source_rotations": source["rotations"],
        "face_walks": boundaries, "source_nine": source["nine"], "body_edges": sorted(body),
        "possible_singletons": palettes.singleton, "possible_pairs": palettes.pairs,
        "nine_colour_partitions": palettes.enumerate_partitions(),
        "joint_colour_classes": [list(bits(row)) for row in palettes.compatible],
        "fixed_rotation": fixed[1],
        "reembedding": {"pages": [p[1] for p in possible], "colour_tests": reembed[1]},
        "global_colour_search": stats, "candidate_ids": [row["id"] for row in candidates],
    }
    print(source["name"], "unrestricted partitions", len(candidates), "colour-feasible candidates")
    return result, candidates


def json_text(data):
    return json.dumps(data, sort_keys=True, indent=2) + "\n"


def replay(write=False):
    sources = []
    graphs = {}
    for source in json.loads(B_SOURCE.read_text()):
        row, candidates = scan_body(source)
        sources.append(row)
        identity = frozenset(map(tuple, row["body_edges"]))
        if identity in graphs:
            assert graphs[identity] == candidates
        else:
            graphs[identity] = candidates
    candidates = list(it.chain.from_iterable(graphs.values()))
    packet = {"bodies": sources, "candidates": candidates}
    # A compact JSON encoding still keeps every labelled edge, rotation and word.
    canonical = json.dumps(packet, sort_keys=True, separators=(",", ":")) + "\n"
    path = HERE / "body-audit.json"
    if write:
        path.write_text(canonical, encoding="utf-8")
    else:
        assert json.loads(path.read_text(encoding="utf-8")) == json.loads(canonical)
    return packet


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="write the deterministic body audit")
    replay(parser.parse_args().write)
