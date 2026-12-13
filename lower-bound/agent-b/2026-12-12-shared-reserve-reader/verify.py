#!/usr/bin/env python3
"""Replay three literal overlapping receiver mounts, using only the standard library."""
import itertools
import json
from pathlib import Path

from rotation_replay import edge, verify_pages


def clique(vertices):
    return set(itertools.combinations(sorted(vertices), 2))


def words(edges, palette):
    n = 13
    guards = range(4, 12)
    others = (0, 1, 2, 3, 12)
    fixed = {u: u - 4 for u in guards}
    domains = [set(range(palette)) - {fixed[v] for v in guards if edge(u, v) in edges} for u in others]
    for colours in itertools.product(*map(sorted, domains)):
        word = fixed | dict(zip(others, colours))
        if all(word[u] != word[v] for u, v in edges):
            yield tuple(word[u] for u in range(n))


def verify(chart, mode_counts):
    pages = verify_pages(chart)
    assert chart['n'] == 13 and list(map(len, pages)) == [29, 30]
    edges = pages[0] | pages[1]
    host = [set(map(tuple, p)) for p in chart['host']]
    assert all(p == {e for e in q if max(e) < 12} & p for p, q in zip(host, pages))
    stem = host[0] | host[1]
    assert not host[0] & host[1] and len(stem) == 45
    fold = lambda u: (0 if u == 1 else 2 if u == 3 else u)
    folded = [edge(fold(u), fold(v)) for u, v in stem]
    assert len(set(folded)) == len(folded) and set(folded) == clique(set(range(12)) - {1, 3})
    axes = [[0, 1], [2, 3]]
    assert chart['axes'] == axes and chart['axis'] == axes[1]
    guards = set(range(4, 12))
    common = set(chart['common'])
    assert len(common) == 6 and common <= guards
    receiver = common | {2, 3, 12}
    cap = clique(receiver) - {(2, 3)}
    assert edges == stem | cap
    assert len(cap & stem) == 21
    allowed_u, = [i - 4 for i in guards - common if edge(i, 2) not in edges]
    allowed_v, = [i - 4 for i in guards - common if edge(i, 3) not in edges]
    assert allowed_u != allowed_v
    cross, = [f for f in stem if {f[0], f[1]} & {0, 1} and {f[0], f[1]} & {2, 3}]
    palette9 = set(words(edges, 9))
    assert tuple(chart['word9']) in palette9
    assert list(words(edges, 8)) == []
    counts = {}
    for w in palette9:
        key = ''.join(str(int(w[a] == w[b])) for a, b in axes)
        counts[key] = counts.get(key, 0) + 1
    assert counts == mode_counts
    assert {(w[2], w[3], w[12]) for w in palette9} == {
        (8, 8, allowed_u), (8, 8, allowed_v), (allowed_u, 8, allowed_v),
        (8, allowed_v, allowed_u), (allowed_u, allowed_v, 8),
    }
    release = [w for w in words(edges - {cross}, 9) if w[0] == w[1] == w[2] == w[3]]
    assert len(release) == 2 and {w[12] for w in release} == {allowed_u, allowed_v}
    print('13/59, pages 29+30; modes', sorted(counts.items()), 'held', cross, 'two quiet escapes')


def main():
    charts = json.loads(Path(__file__).with_name('certificate.json').read_text())
    expected = [{'00': 52, '01': 36, '10': 2}, {'00': 40, '01': 28, '10': 2},
                {'00': 40, '01': 28, '10': 2}]
    for chart, counts in zip(charts, expected, strict=True):
        verify(chart, counts)


if __name__ == '__main__':
    main()
