"""Check the two Ore assemblies and replay their exact palette projections."""

from itertools import combinations, product
import json
from pathlib import Path

import networkx as nx


def edge(a, b):
    return tuple(sorted((a, b)))


def clique(vertices):
    return {edge(a, b) for a, b in combinations(vertices, 2)}


def check_pages(n, rows):
    pages = [set(map(tuple, page)) for page in rows]
    assert not pages[0] & pages[1]
    for page, row in zip(pages, rows):
        assert len(page) == len(row)
        assert all(0 <= a < b < n for a, b in page)
        graph = nx.Graph()
        graph.add_nodes_from(range(n))
        graph.add_edges_from(page)
        assert nx.is_planar(graph)
    return set.union(*pages)


def mask(word, flags):
    return tuple(int(word[a] == word[b]) for a, b in flags)


def proper(word, edges):
    return all(word[a] != word[b] for a, b in edges)


def check_sources(packet):
    base = packet["sources"]
    sources = {}
    for n in (15, 21, 27):
        board = base[str(n)]
        edges = check_pages(n, board["pages"])
        flags = list(map(tuple, board["flags"]))
        words = {tuple(bits): word for bits, word in board["words"]}
        assert set(words) == set(product(range(2), repeat=len(flags)))
        for bits, word in words.items():
            assert len(word) == n and set(word) <= set(range(9))
            assert proper(word, edges) and mask(word, flags) == bits

        if n == 15:
            split = board["split_count"]
            assert 0 < split < 6 and flags == [(0, 1)]
            expected = clique(range(7)) - {(0, 1)} | clique(range(7, 13))
            expected |= {(0 if v < 7 + split else 1, v) for v in range(7, 13)}
            expected |= {edge(a, b) for a, b in product(range(13), (13, 14))}
            expected.add((13, 14))
        else:
            parent = sources[n-6]
            new_sites = set(range(n-6, n))
            deleted = tuple(board["split"])
            assert deleted in parent["edges"] and not set(deleted) & {13, 14}
            contacts = set(map(tuple, board["attachments"]))
            assert len(contacts) == 6
            assert {a for a, _ in contacts} == set(deleted)
            assert {b for _, b in contacts} == new_sites
            expected = parent["edges"] - {deleted} | clique(new_sites) | contacts
            expected |= {edge(a, b) for a, b in product((13, 14), new_sites)}
            assert flags == parent["flags"] + [deleted]
        assert edges == expected

        # In six body hues the newly deleted edge's endpoints must agree,
        # either by the left K7-minus-edge or by induction on the parent.
        # Their neighbours cover the fresh K6, which would then have only
        # five available hues. The two adjacent apices need two more hues.
        sources[n] = {"edges": edges, "flags": flags, "words": words}
    return sources


def position(board, sources, groups):
    maps = [{int(a): b for a, b in row.items()} for row in board["maps"]]
    used = set()
    donor_edges = set()
    for i, (mapping, order) in enumerate(zip(maps, board["donor_order"], strict=True)):
        assert set(mapping) == set(range(order)) and len(set(mapping.values())) == order
        assert (set(mapping.values()) & used) == groups[i]
        used.update(mapping.values())
        donor_edges |= {edge(mapping[a], mapping[b]) for a, b in sources[order]["edges"]}
    n = board["n"]
    assert used == set(range(n))
    edges = check_pages(n, board["pages"])
    comparison_edges = set(map(tuple, board["contacts"]))
    assert not comparison_edges & donor_edges
    assert edges == donor_edges | comparison_edges
    return maps, edges, comparison_edges


def place(word, into, labels, fixed):
    """Extend an injective partial relabelling of the nine colours."""
    assert len(set(fixed.values())) == len(fixed)
    rest = sorted(set(range(9)) - set(fixed.values()))
    fixed.update(zip(sorted(set(range(9)) - set(fixed)), rest, strict=True))
    for vertex, target in labels.items():
        colour = fixed[word[vertex]]
        assert into[target] in (-1, colour)
        into[target] = colour


def put_arm(into, labels, word, root_colour, leaf_used, probe=None):
    rule = {word[8]: root_colour}
    if probe is not None:
        assert word[0] != word[8]
        rule[word[0]] = probe
    if word[11] not in rule:
        rule[word[11]] = min(set(range(9)) - set(rule.values()) - leaf_used)
    leaf_colour = rule[word[11]]
    assert leaf_colour not in leaf_used
    place(word, into, labels, rule)
    leaf_used.add(leaf_colour)


def check_triangle(board, sources):
    maps, edges, contacts = position(board, sources, [set(), {0}, {0}])
    assert board["n"] == 61 and len(edges) == 303 and board["donor_order"] == [21]*3
    leaves = [m[11] for m in maps]
    assert all(m[8] == 0 for m in maps)
    assert board["flags"] == [[0, v] for v in leaves] and contacts == clique(leaves)
    accepted = 0
    for choices in product(sources[21]["words"], repeat=3):
        if sum(a[1] for a in choices) > 1:
            continue
        output = [-1]*61
        used = set()
        for labels, bits in zip(maps, choices, strict=True):
            put_arm(output, labels, sources[21]["words"][bits], 0, used)
            assert mask([output[labels[v]] for v in range(21)], sources[21]["flags"]) == bits
        assert min(output) >= 0 and proper(output, edges)
        accepted += 1
    assert accepted == 32
    print("61/303: 4 leaf-agreement modes, all 32 full donor-flag modes verified")


def check_two_roots(board, coupling, sources):
    roots = (8, 15)
    maps, edges, contacts = position(board, sources, [set(), {8}, {8}, {15}, {15}])
    assert board["n"] == 107 and len(edges) == 538
    assert board["donor_order"] == [27, 21, 21, 21, 21]
    assert maps[0] == dict(enumerate(range(27)))
    groups = [[11, maps[1][11], maps[2][11]], [19, maps[3][11], maps[4][11]]]
    assert contacts == clique(groups[0]) | clique(groups[1])
    assert board["flags"] == [[[r, v] for v in group] for r, group in zip(roots, groups)]
    for i, m in enumerate(maps[1:]):
        assert m[8] == roots[i//2]

    cross = tuple(coupling["edge"])
    assert cross == (maps[1][0], maps[3][0]) and cross not in edges
    assert coupling["anchor"] == 13
    changed = [row.copy() for row in board["pages"]]
    changed[coupling["page"]].append(cross)
    final = check_pages(107, changed)
    assert len(final) == 539 and final == edges | {cross}

    base_count = coupled_count = 0
    for core_bits, arms in product(sources[27]["words"], product(sources[21]["words"], repeat=4)):
        if core_bits[1] + arms[0][1] + arms[1][1] > 1:
            continue
        if core_bits[2] + arms[2][1] + arms[3][1] > 1:
            continue
        core = sources[27]["words"][core_bits]
        for probe_bits in product(range(2), repeat=2):
            into = core[:] + [-1]*80
            colour_anchor = core[13]
            previous_probe = None
            for j, (root, group, flag) in enumerate(zip(roots, groups, probe_bits)):
                root_colour = core[root]
                centre_colour = core[group[0]]
                assert colour_anchor not in (root_colour, centre_colour)
                probe_colour = colour_anchor if flag else min(
                    set(range(9)) - {colour_anchor, root_colour, centre_colour, previous_probe})
                used = {centre_colour}
                left = 2*j
                put_arm(into, maps[1+left], sources[21]["words"][arms[left]], root_colour, used, probe_colour)
                put_arm(into, maps[2+left], sources[21]["words"][arms[left+1]], root_colour, used)
                previous_probe = probe_colour
            assert min(into) >= 0 and proper(into, edges)
            for m, bits in zip(maps[1:], arms, strict=True):
                assert mask([into[m[v]] for v in range(21)], sources[21]["flags"]) == bits
            assert mask(into, [(13, cross[0]), (13, cross[1])]) == probe_bits
            base_count += 1
            if not all(probe_bits):
                assert proper(into, final)
                coupled_count += 1
    assert (base_count, coupled_count) == (2048, 1536)
    print("107/538 to 107/539: 2,048 -> 1,536 full rooted modes; 512 original modes in both")


def main():
    packet = json.loads(Path(__file__).with_name("certificate.json").read_text())
    sources = check_sources(packet)
    check_triangle(packet["triangle"], sources)
    check_two_roots(packet["two_roots"], packet["coupling"], sources)
    for row in packet["dual_controls"]:
        n, data = row["n"], row["best"]
        union = check_pages(n+2, data["pages"])
        assert sources[n]["edges"] <= union and (n,n+1) in union
        assert all(proper(word, union) and mask(word, sources[n]["flags"]) == tuple(bits)
                   for bits, word in data["words"])
        assert len(data["words"]) == 2**len(sources[n]["flags"])
        print(f"{n+2}/{len(union)} dual receiver control: all donor modes verified")


if __name__ == "__main__":
    main()
