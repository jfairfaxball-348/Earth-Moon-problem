#!/usr/bin/env python3
"""Check the new paths, both rotations and literal ruling-out words."""
from pathlib import Path
import json

from rotation_replay import edge, verify_pages


def replay(d, typ):
    p = verify_pages(d)
    e = p[0] | p[1]
    n = d['n']
    x, y = d['held']
    held = edge(x, y)
    assert held in e
    probes = d['probes']
    k = len(probes)
    base = n - k
    assert set(probes) == set(range(base, n)) and max(x, y) < base
    supports = [set(s) for s in d['support']]
    assert [len(s) for s in supports] == ({'pair':[8, 8], 'path':[8, 7, 8], 'joined':[8, 8, 8]}[typ])
    assert all({x, y} <= s <= set(range(base)) for s in supports)
    internal = {edge(a, b) for a, b in zip(probes, probes[1:])}
    spokes = {edge(a, b) for a, S in zip(probes, supports) for b in S}
    assert internal | spokes == {f for f in e if max(f) >= base}
    old = e - internal - spokes
    word = d['word9']
    quiet = d['eq_word']
    for w, es in ((word, e), (quiet, e - {held})):
        assert len(w) == n and set(w) == set(range(9))
        assert all(w[u] != w[v] for u, v in es)
    assert quiet[x] == quiet[y]
    if typ == 'pair':
        old_word = d['lost']
        assert len(old_word) == base and set(old_word) == set(range(9))
        assert all(old_word[u] != old_word[v] for u, v in old)
        l, r = [set(range(9)) - {old_word[u] for u in s} for s in supports]
        assert l == r and len(l) == 1
    elif typ == 'path':
        old_word = d['old_extended_word']
        left, centre, right = probes
        f = edge(*d['cut_spoke'])
        assert f not in e and centre in f and max(f) < n - 1
        assert len(old_word) == n - 1 and set(old_word) == set(range(9))
        old_pair = {g for g in e if max(g) < n - 1} | {f}
        assert all(old_word[u] != old_word[v] for u, v in old_pair)
        l, m, r = [set(range(9)) - {old_word[u] for u in s} for s in supports]
        assert len(l) == len(r) == 1 and l != r and l | r == m
    else:
        l, r = d['old_words']
        assert all(len(w) == base and set(w) == set(range(9)) and all(w[u] != w[v] for u, v in old) for w in (l, r))
        m0, m1, m2 = [set(range(9)) - {l[u] for u in s} for s in supports]
        assert len(m0) == 1 and m0 == m1
        before = d['left_original']
        assert len(before) == n - 1 and before[:base] == r
        assert all(before[u] != before[v] for u,v in e if v < n-1)
        q0, q1, q2 = [set(range(9)) - {r[u] for u in s} for s in supports]
        assert len(q0) == len(q1) == 1 and q0 != q1 and q1 == q2
        f = edge(*d['restored'])
        assert f in e and probes[1] in f
        u, = set(f) - {probes[1]}
        assert r[u] in q0 and u in supports[1]
    print(f'{n}/{len(e)}: both planar layers, {typ} veto, retained quiet word, full nine-word')


if __name__ == '__main__':
    doc = json.loads(Path(__file__).with_name('certificate.json').read_text())
    for typ in ('pair', 'path', 'joined'):
        for d in doc[typ]:
            replay(d, typ)
