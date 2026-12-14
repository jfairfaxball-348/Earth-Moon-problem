"""All independent partitions of every S025 graph. See README.md."""

import argparse
import sys
from collections import Counter
from functools import cache
from math import prod
from pathlib import Path

import networkx as nx

HERE = Path(__file__).resolve().parent
LEGACY = HERE.parent / "2026-12-12-nonedge-mergers"
sys.path.insert(0, str(LEGACY))
import verify


# Count every labelled partition, without any biplanarity test.
def labelled(row, reverse):
    base = nx.from_graph6_bytes(row["graph6"].encode())
    choices = [[] for _ in base]
    for C in nx.enumerate_all_cliques(nx.complement(base)):
        C.sort(reverse=reverse)
        choices[C[0]].append(C[1:])
    order = sorted(base, reverse=reverse)

    @cache
    def calc(w):
        i = next((j for j in order if w[j]), None)
        if i is None:
            return 1
        total = 0
        for group in choices[i]:
            ways = prod(w[j] for j in group)
            if not ways:
                continue
            rem = list(w)
            rem[i] -= 1
            for j in group:
                rem[j] -= 1
            total += ways * calc(tuple(rem))
        return total

    answer = calc(tuple(row["weights"]))
    calc.cache_clear()
    return answer


def bits(mask):
    while mask:
        low = mask & -mask
        yield low.bit_length() - 1
        mask -= low


def clique(g, sites, size):
    while sites.bit_count() >= size:
        low = sites & -sites
        sites -= low
        if size == 1 or clique(g, g[low.bit_length() - 1] & sites, size - 1):
            return True
    return False


def possibilities(row, count, reverse):
    edges, bags = verify.blowup(row["graph6"], row["weights"])
    base = nx.from_graph6_bytes(row["graph6"].encode())
    initial = [0] * row["n"]
    for u, v in edges:
        initial[u] |= 1 << v
        initial[v] |= 1 << u
    assert not clique(initial, (1 << len(initial)) - 1, 9)
    types = []
    for s in nx.enumerate_all_cliques(nx.complement(base)):
        if len(s) == 1:
            continue
        nbr = 0
        for j in s:
            nbr |= initial[bags[j][0]]
        if not clique(initial, nbr, 8):
            types.append((sum(1 << i for i in s), tuple(s)))
    types.sort(reverse=reverse)
    free = [sum(1 << v for v in vs) for vs in bags]
    pattern = []

    # After a merge, only the representative keeps a live neighbourhood.
    # No later operation can use that vertex in a new fibre.
    def rec(g, n, m, start, weight):
        count["free"] += 1
        count["labelled free"] += weight
        if m <= 6 * n - 12:
            yield tuple(sorted(pattern)), n, m, weight
        else:
            count["Euler"] += weight
        # A density failure does not prune refinements using new fibres.
        for k in range(start, len(types)):
            kind, indices = types[k]
            used = 0
            nbr = 0
            lost = 0
            for i in indices:
                if not free[i]:
                    break
                bit = free[i] & -free[i]
                used |= bit
                w = g[bit.bit_length() - 1]
                nbr |= w
                lost += w.bit_count()
            else:
                if clique(g, nbr, 8):
                    count["clique"] += 1
                    continue
                assert not used & nbr
                rep = used & -used
                new = g.copy()
                new[rep.bit_length() - 1] = nbr
                for j in bits(nbr):
                    new[j] = (new[j] & ~used) | rep
                choices = prod(free[i].bit_count() for i in indices)
                ways, rem = divmod(weight * choices, pattern.count(kind) + 1)
                assert not rem
                for i in indices:
                    free[i] ^= used & free[i]
                pattern.append(kind)
                yield from rec(
                    new, n - len(indices) + 1, m - lost + nbr.bit_count(), k, ways
                )
                pattern.pop()
                for i in indices:
                    free[i] |= used & bag_masks[i]

    bag_masks = free.copy()
    yield from rec(initial, len(initial), len(edges), 0, 1)


def rebuild(edges, bags, pattern):
    # Labels in the certificate: all nonsingleton fibres in mask order,
    # then singletons in bag order. Use disjoint original labels throughout.
    pos = [0] * len(bags)
    project = {}
    targets = [[] for bag in bags]
    for y, s in enumerate(pattern):
        for j in bits(s):
            v = bags[j][pos[j]]
            pos[j] += 1
            project[v] = y
            targets[j].append(y)
    n = len(pattern)
    for j, bag in enumerate(bags):
        for v in bag[pos[j] :]:
            project[v] = n
            targets[j].append(n)
            n += 1
    assert len(project) == sum(map(len, bags))
    h = nx.empty_graph(n)
    h.add_edges_from((project[u], project[v]) for u, v in edges)
    assert not nx.number_of_selfloops(h)
    return h, targets


def transfer(bag_word, targets):
    # Find distinct images for the 17 sites of one obstruction.
    owner = {}

    def augment(i, seen):
        for v in targets[bag_word[i]]:
            if v in seen:
                continue
            seen.add(v)
            if v not in owner or augment(owner[v], seen):
                owner[v] = i
                return True
        return False

    for i in range(len(bag_word)):
        if not augment(i, set()):
            return None
    return sorted(owner, key=owner.get)


def check(reverse=False):
    library = verify.obstruction_library()
    # Also verify the S003 order, edge hashes, twin classes, parent maps,
    # integer dual weights and proper ten-colourings.
    singles = sum(verify.s025(library).values())
    rows = verify.read(verify.S025 / "TRANSFER_271.json")["rows"]
    parents = verify.read(LEGACY / "parent_witnesses.json")
    records = verify.read(HERE / "maps.json")
    extra = {(i, tuple(s)): (tag, img) for i, s, tag, img in records}
    assert len(records) == len(extra) == 124
    count = Counter()
    hist = Counter()
    by_size = Counter()
    for i, (row, card) in enumerate(zip(rows, parents, strict=True)):
        edges, bags = verify.blowup(row["graph6"], row["weights"])
        bag = {v: j for j, vs in enumerate(bags) for v in vs}
        words = [
            (tag, [bag[v] for v in img])
            for tag, img in [(row["tag"], row["vertex_map"]), *card["maps"]]
        ]
        count["partitions"] += labelled(row, reverse)
        for pattern, n, m, weight in possibilities(row, count, reverse):
            h, targets = rebuild(edges, bags, pattern)
            assert len(h) == n and h.size() == m
            hist[len(pattern)] += 1
            by_size[len(pattern)] += weight
            for tag, word in words:
                img = transfer(word, targets)
                if img is not None:
                    count["inherited patterns"] += 1
                    count["inherited"] += weight
                    break
            else:
                tag, img = extra.pop((i, pattern))
                count["extra patterns"] += 1
                count["extra"] += weight
            verify.check_map(h, tag, img, library)
    assert not extra
    count["K9"] = count["partitions"] - count["labelled free"]
    assert (
        count["Euler"] + count["inherited"] + count["extra"] == count["labelled free"]
    )
    assert hist == {
        0: 271,
        1: 1531,
        2: 2813,
        3: 1338,
        4: 545,
        5: 177,
        6: 173,
        7: 40,
        8: 17,
        9: 5,
        10: 1,
    }
    assert count["free"] == 752553 and count["partitions"] == 266409933395323894430
    assert count["labelled free"] == 710882269556793
    assert count["Euler"] == 710882104048330
    assert count["inherited"] == 165385596 and count["extra"] == 122867
    assert singles == 214282
    print("Class counts before map checks", dict(sorted(hist.items())))
    print("Labelled counts before map checks", dict(sorted(by_size.items())))
    print(dict(sorted(count.items())))
    print("At least two nonsingleton fibres", count["partitions"] - len(rows) - singles)
    print("All quotients excluded on", len(rows), "parents.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    parser = argparse.ArgumentParser()
    parser.add_argument("--reverse", action="store_true")
    check(parser.parse_args().reverse)
