"""Native two-bank certificates and a structural replay of their rank-nine donors."""
from itertools import combinations, product
from pathlib import Path
import json

from rotation_replay import edge, verify_pages


def k(sites):
    return set(combinations(sorted(sites), 2))


def join(left, right):
    return {edge(a, b) for a, b in product(left, right)}


def reconstruct(initial, steps):
    p = [q.copy() for q in initial]
    chosen = set(range(11))
    for step in steps:
        if 'pre_pages' in step:
            z = [set(map(tuple, q)) for q in step['pre_pages']]
            assert not z[0] & z[1] and z[0] | z[1] == p[0] | p[1]
            p = z
        x, y = step['split']
        block = set(step['block'])
        assert x in chosen and y not in chosen and y in block and chosen & block == {x}
        q = [set(map(tuple, page)) for page in step['tile_pages']]
        assert not q[0] & q[1]
        if step.get('cap'):
            mapping = {int(a): b for a, b in step['tile_map'].items()}
            assert set(mapping) == set(range(11)) and set(mapping.values()) == block
            assert {mapping[0], mapping[1]} == {x, y}
            need = {edge(mapping[a], mapping[b]) for a, b in (initial[0] | initial[1]) - {(0, 1)}}
        else:
            assert len(block) == 9
            need = k(block) - {edge(x, y)}
        assert q[0] | q[1] == need
        p = [{edge(y if i and a == x else a, y if i and b == x else b) for a, b in p[i]} | q[i]
             for i in (0, 1)]
        assert not p[0] & p[1]
        chosen |= block
    return chosen, p


def verify(doc):
    initial = [set(map(tuple, page)) for page in doc['seed']]
    cycle = {edge(a, 6 + (a - 5) % 5) for a in range(6, 11)}
    assert initial[0] | initial[1] == k(range(6)) | join(range(6), range(6, 11)) | cycle
    assert not initial[0] & initial[1]
    for d in doc['charts']:
        n = d['n']
        p = verify_pages(d)
        e = p[0] | p[1]
        left, right = set(d['bank']), set(d['bank2'])
        a, b = set(d['anchor']), set(d['anchor2'])
        assert len(left) == len(right) == 8 and len(left & right) == 6
        assert len(a) == len(b) == 5 and len(a & b) == 4
        old, body = reconstruct(initial, d['steps'])
        assert old == set(range(d['base_n']))
        assert n == len(old) + 4 and d['new'] == n - 1
        assert left & old == a and right & old == b
        assert len((left - old) & (right - old)) == 2
        rim = {edge(*d['rim_edge'])} if 'rim_edge' in d else set()
        assert e == body[0] | body[1] | k(left) | k(right) | rim
        if rim:
            f, = rim
            assert set(f) == (left ^ right) - old
            w0 = d['held_equal_word']
            assert len(w0) == n and set(w0) == set(range(9))
            assert w0[f[0]] == w0[f[1]] and all(w0[a] != w0[b] for a, b in e - rim)
            assert sum(f in q for q in p) == 1
        private = left ^ right
        old_cross = edge(*sorted(private & old))
        assert {f for f in e if set(f) <= private} == (
            {edge(*sorted(left - right)), edge(*sorted(right - left)), old_cross} | rim
        )
        assert {f for f in e if set(f) <= old} == body[0] | body[1]
        assert {x for x in old - (a | b) if len({u for u in left if edge(x, u) in e}) > 5} == set()
        assert {x for x in old - (a | b) if len({u for u in right if edge(x, u) in e}) > 5} == set()
        assert set(d['modes']) == {'0', '1'}
        for flag, w in d['modes'].items():
            assert len(w) == n and set(w) == set(range(9))
            assert all(w[u] != w[v] for u, v in e)
            spare1, = set(w) - {w[x] for x in left}
            spare2, = set(w) - {w[x] for x in right}
            assert (spare1 != spare2) == bool(int(flag))
        if d['steps'][-1].get('cap'):
            def n_cliques(L, S, k0):
                if not k0:
                    yield S
                for i, v in enumerate(L):
                    if len(L) - i < k0 or not k0:
                        break
                    yield from n_cliques([u for u in L[i + 1:] if edge(v, u) in e], S | {v}, k0 - 1)
            local = list(n_cliques(list(range(n)), set(), 8))
            assert len(local) == (4 if rim else 3) and all(C <= left | right for C in local)
        text = '; real reserved rim edge also checked' if rim else ''
        print(f"{n}/{len(e)}; pages {len(p[0])}+{len(p[1])}; real K6 overlap and both spare states{text}")


if __name__ == '__main__':
    root = Path(__file__).parent
    doc = json.loads((root / 'certificate.json').read_text())
    verify(doc)
    verify({'seed': doc['seed'], 'charts': json.loads((root / 'rolling-receipt.json').read_text())['charts']})
