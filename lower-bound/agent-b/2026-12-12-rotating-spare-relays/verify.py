"""Recheck native relay rotations, exact ordinary-nine modes, and rank."""
import json
from itertools import combinations
from pathlib import Path
from rotation_replay import verify_pages, edge


def clique(S):
    return set(combinations(sorted(S), 2))


def pattern(W, B):
    miss = []
    for s in B:
        h, = set(range(9)) - {W[u] for u in s}
        miss.append(h)
    return ''.join(str(int(x == y)) for x, y in combinations(miss, 2))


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
            need = clique(block) - {edge(x, y)}
        assert q[0] | q[1] == need
        p = [{edge(y if i and a == x else a, y if i and b == x else b) for a, b in p[i]} | q[i]
             for i in (0, 1)]
        assert not p[0] & p[1]
        chosen |= block
    return chosen, p


def check_three(r, seed):
    P = verify_pages(r)
    F = P[0] | P[1]
    n = r['n']
    B = [set(s) for s in r['banks']]
    a,b,c = B
    assert all(len(S)==8 and clique(S)<=F for S in B)
    assert len(a&b)==6 and len(b&c)==6
    freeze = b-a <= c
    expect = {'000','001','100','111'} | (set() if freeze else {'010'})
    assert set(r['modes']) == expect
    old, body = reconstruct(seed, r['steps'])
    assert old == set(range(r['base_n'])) and (body[0] | body[1]) <= F
    for f, w in r['modes'].items():
        assert len(w)==n and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in F)
        assert pattern(w,B)==f
    print(f'{n}/{len(F)}; overlaps {len(a&b)}/{len(b&c)}/{len(a&c)}; exactly {sorted(expect)}')


if __name__ == '__main__':
    d = json.loads(Path(__file__).with_name('chains.json').read_text())
    seed = [set(map(tuple, q)) for q in d['seed']]
    cycle = {edge(a, 6 + (a - 5) % 5) for a in range(6, 11)}
    assert seed[0] | seed[1] == (clique(range(6)) | {edge(a,b) for a in range(6) for b in range(6,11)} | cycle)
    assert not seed[0] & seed[1]
    for r in d['charts']:
        check_three(r, seed)
