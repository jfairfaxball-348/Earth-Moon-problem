"""All independent partitions of the seven 38-vertex graphs."""

import argparse
import subprocess
from collections import Counter
from itertools import product

import networkx as nx
from check import HERE, bits, possibilities, verify
from seven import bags_and_types, cases


def internal(i, side, g, blocks, proofs, library, counts):
    # Keep the symmetries of the whole input, including the cross edges.
    sites = set(range(19 * side, 19 * side + 19))
    bags = [bag for bag in blocks if bag[0] in sites]
    assert {v for bag in bags for v in bag} == sites
    base = nx.empty_graph(len(bags))
    base.add_edges_from(
        (j, k) for j in base for k in range(j) if g.has_edge(bags[j][0], bags[k][0])
    )
    row = {
        "graph6": nx.to_graph6_bytes(base, header=False).strip().decode(),
        "weights": list(map(len, bags)),
        "n": 19,
    }
    for pattern, n, m, _ in possibilities(row, Counter(), False):
        pos = [0] * len(bags)
        projection = {}
        for mask in pattern:
            group = [bags[j][pos[j]] for j in bits(mask)]
            assert not g.subgraph(group).size()
            for j in bits(mask):
                pos[j] += 1
            projection.update(dict.fromkeys(group, min(group)))
        h = nx.relabel_nodes(g.subgraph(sites), projection)
        assert len(h) == n and h.size() == m and not nx.number_of_selfloops(h)
        key = i, side, pattern
        if key in proofs:
            verify.check_map(h, *proofs.pop(key), library)
            counts["half maps"] += 1
        else:
            counts["right" if side else "left"] += 1
            yield h, projection


def assemble(proofs, library, counts):
    pairs = []
    for i, g, _ in cases():
        bags, _ = bags_and_types(g)
        halves = [
            list(internal(i, side, g, bags, proofs, library, counts)) for side in (0, 1)
        ]
        for (left, lp), (right, rp) in product(*halves):
            g0 = nx.relabel_nodes(g, lp | rp)
            assert not nx.number_of_selfloops(g0) and len(g0) == len(left) + len(right)
            if any(len(c) >= 9 for c in nx.find_cliques(g0)):
                counts["initial K9"] += 1
                continue

            # Highest cross-degree first. The original labels break ties.
            def order(h, full=g0):
                return sorted(
                    h, key=lambda x: (h.degree(x) - full.degree(x), -h.degree(x), x)
                )

            a, b = order(left), order(right)
            h = nx.relabel_nodes(g0, {v: j for j, v in enumerate(a + b)})
            pairs.append((i, len(a), len(b), h))
            counts["inputs"] += 1
    return pairs


def matchings(command, pairs, swap):
    data = [str(len(pairs))]
    for _, a, b, g in pairs:
        order = list(range(a + b))
        if swap:
            order = order[a:] + order[:a]
            a, b = b, a
        index = {v: j for j, v in enumerate(order)}
        masks = [sum(1 << index[y] for y in g[x]) for x in order]
        data.append(" ".join(map(str, [a, b, *masks])))
    result = subprocess.run(
        command,
        input="\n".join(data) + "\n",
        stdout=subprocess.PIPE,
        text=True,
        check=True,
    )
    lines = result.stdout.splitlines()
    end, count, nodes = lines.pop().split()
    assert end == "END" and int(count) == len(pairs)
    keep = {}
    for line in lines:
        idx, d, *flat = map(int, line.split())
        assert 0 <= idx < len(pairs) and d >= 0
        p = tuple(
            sorted(zip(flat[int(swap) :: 2], flat[int(not swap) :: 2], strict=True))
        )
        assert (idx, p) not in keep
        keep[idx, p] = d
    print("Reversed" if swap else "Forward", "nodes", nodes, "outputs", len(keep))
    return keep


def prove(pairs, keep, proofs, library, counts):
    for (idx, p), d in sorted(keep.items()):
        i, a, b, g = pairs[idx]
        assert len({x for x, _ in p}) == len({y for _, y in p}) == len(p)
        assert all(0 <= x < a and 0 <= y < b and not g.has_edge(x, a + y) for x, y in p)
        h = nx.relabel_nodes(g, {a + y: x for x, y in p})
        assert len(h) == a + b - len(p) and not nx.number_of_selfloops(h)
        assert 6 * len(h) - 12 - h.size() == d
        counts["matched " + str(len(p))] += 1
        if (idx, p) in proofs:
            verify.check_map(h, *proofs.pop((idx, p)), library)
            counts["whole maps"] += 1
            continue
        # At d=0 each layer needs a cycle on the separator. At d=1 the
        # second layer still needs at least one edge on it (see README).
        cut = set(range(4))
        sizes = sorted(map(len, nx.connected_components(h.subgraph(set(h) - cut))))
        assert len(sizes) == 2 and sizes[0] >= 2
        assert d in (0, 1) and h.subgraph(cut).size() < (6 if d == 0 else 4)
        counts["separator " + str(d)] += 1
        print("Separator", i, idx, p, "order", len(h), "deficit", d, "pieces", sizes)


def main(command, audit):
    library = verify.obstruction_library()
    assert sum(verify.seven().values()) == 57662
    counts = Counter()
    records = verify.read(HERE / "half_maps.json")
    half = {(i, side, tuple(p)): (tag, img) for i, side, p, tag, img in records}
    assert len(half) == len(records)
    pairs = assemble(half, library, counts)
    assert not half and len(pairs) == 1259
    keep = matchings(command, pairs, False)
    if audit:
        assert keep == matchings(command, pairs, True)
    records = verify.read(HERE / "final_maps.json")
    whole = {(idx, tuple(map(tuple, p))): (tag, img) for idx, p, tag, img in records}
    assert len(whole) == len(records) == 91
    prove(pairs, keep, whole, library, counts)
    assert not whole and len(keep) == 102
    assert counts["separator 0"] == 10 and counts["separator 1"] == 1
    print(dict(counts))
    print("Every quotient excluded on all seven parents.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    parser = argparse.ArgumentParser()
    parser.add_argument("--audit", action="store_true")
    parser.add_argument("command", nargs="+", help="compiled cross.cpp executable")
    args = parser.parse_args()
    main(args.command, args.audit)
