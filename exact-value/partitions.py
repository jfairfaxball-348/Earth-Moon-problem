"""Unlabelled stable partitions, represented by tuples of vertex bitsets."""
from collections import Counter
from itertools import combinations
from math import factorial, prod


def stable_partitions(n, edges):
    neighbours = [0] * n
    for u, v in edges:
        neighbours[u] |= 1 << v
        neighbours[v] |= 1 << u

    def extend(v, blocks):
        if v == n:
            yield tuple(blocks)
            return
        for i in range(len(blocks)):
            if not neighbours[v] & blocks[i]:
                blocks[i] |= 1 << v
                yield from extend(v + 1, blocks)
                blocks[i] ^= 1 << v
        blocks.append(1 << v)
        yield from extend(v + 1, blocks)
        blocks.pop()

    yield from extend(0, [])


def profile(partition):
    return tuple(sorted(block.bit_count() for block in partition))


def orbit_size(shape):
    counts = Counter(shape)
    stabilizer = prod(factorial(size) ** count * factorial(count)
                     for size, count in counts.items())
    return factorial(sum(shape)) // stabilizer


def nonedges(n, edges):
    return [edge for edge in combinations(range(n), 2) if edge not in edges]


def required_mask(partition, pairs):
    """Every same-block pair must be a nonedge of the aligned second layer."""
    labels = {v: i for i, block in enumerate(partition)
              for v in range(block.bit_length()) if block & (1 << v)}
    return sum(1 << i for i, (u, v) in enumerate(pairs) if labels[u] == labels[v])
