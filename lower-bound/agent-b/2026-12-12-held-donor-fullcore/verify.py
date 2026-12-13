"""Read actual rotations, exact two-way nonredundancy and common forest escapes."""
import json
from itertools import combinations, product
from pathlib import Path
from rotation_replay import edge, verify_pages

ROOT = Path(__file__).parent


def rank9(d):
    n = d['n']
    E = {tuple(e) for e in d['edges']}
    K = d['clique']
    assert len(K) == 8 and len(set(K)) == 8 and set(combinations(sorted(K),2)) <= E
    assert all(d['word'][u] != d['word'][v] for u,v in E)
    adj = [set() for _ in range(n)]
    for u, v in E:
        adj[u].add(v)
        adj[v].add(u)
    masks = [255 for _ in range(n)]
    U = set(range(n)) - set(K)
    for i, u in enumerate(K):
        for v in adj[u] & U:
            masks[v] &= ~(1 << i)
    def goes():
        if not U:
            return True
        u = min(U, key=lambda v:(masks[v].bit_count(),-len(adj[v]),v))
        colours = masks[u]
        U.remove(u)
        while colours:
            h = colours & -colours
            colours ^= h
            changed = [v for v in U & adj[u] if masks[v] & h]
            for v in changed:
                masks[v] ^= h
            if goes():
                return True
            for v in changed:
                masks[v] ^= h
        U.add(u)
        return False
    assert not goes()
    return E


def fine(word, E, n):
    assert len(word) == n and set(word) == set(range(9))
    assert all(word[u] != word[v] for u,v in E)


def alpha(W, S):
    return [set(range(9))-{W[u] for u in a} for a in S]


def extend(W, S):
    return any(len({*u}) == len(u) for u in product(*alpha(W, S)))


def main():
    T = json.loads((ROOT/'certificate.json').read_text())
    rank = rank9(T['ranknine'])
    last = []
    for x, size, uid in [('pair', 8, 'lost'), ('triangle', 7, 'old_word')]:
        C = T[x]
        P = verify_pages(C)
        n = C['n']
        E = P[0] | P[1]
        old = {f for f in E if max(f) < 107}
        S = list(map(set,C['support']))
        hold = tuple(C['held'])
        assert rank <= old and len(old) == 590
        assert hold in old
        assert min(sum(v in f for f in E) for v in range(n)) >= 9
        assert all(len(s) == size and set(hold) <= s <= set(range(107)) for s in S)
        assert E - old == ({edge(v,u) for v,s in zip(range(107,n),S) for u in s}
                           | set(combinations(range(107,n),2)))
        fine(C['word9'], E, n)
        quiet = C['eq_word']
        fine(quiet, E-{hold}, n)
        assert quiet[hold[0]] == quiet[hold[1]]
        w0 = C[uid]
        fine(w0, old, 107)
        L = alpha(w0, S)
        assert all(l == L[0] for l in L) and len(L[0]) == n-108
        assert not extend(w0,S)
        last.append((old,hold,w0,S))
        print(f'{n}/{len(E)}: old donor edge held, whole nine-core, exact nine and replayed {x} veto')
    A,B=last
    assert A[:2] == B[:2]
    assert extend(A[2], B[3]) and extend(B[2], A[3])
    print('Each veto is nonredundant on the same old graph and same held edge')

    def check_actual(d, old):
        P = verify_pages(d)
        E = P[0] | P[1]
        n = d['n']
        hold = tuple(d['held'])
        assert old <= E and hold in old
        assert min(sum(v in f for f in E) for v in range(n)) >= 9
        fine(d['word9'], E, n)
        q = d['eq_word']
        fine(q,E-{hold},n)
        assert q[hold[0]] == q[hold[1]]
        return E,q,hold

    for d in T['joint']:
        E,q,hold = check_actual(d,A[0])
        assert d['n'] == 112 and len(E) == 631
        first = {f for f in E if max(f) < 110}
        cap, pair = d['triangle'],d['support']
        assert all(len(s) == 7 and set(hold) <= set(s) <= set(range(107)) for s in cap)
        assert all(len(s) == 8 and set(s) <= set(range(107)) for s in pair)
        assert first-A[0] == (set(combinations(range(107,110),2)) |
           {edge(v,u) for v,s in zip(range(107,110),cap) for u in s})
        assert E-first == ({(110,111)} | {edge(v,u) for v,s in zip(range(110,112),pair) for u in s})
        w0,w1 = d['old_word'],d['extra_reject']
        fine(w0,A[0],107)
        fine(w1,first,110)
        assert not extend(w0,cap) and extend(w0,pair) and not extend(w1,pair)
        assert all(len(t) >= 2 for t in alpha(q,pair))
        print('112/631: two vetoes in one verified whole nine-core, holding an old donor edge')

    for b in T['compact']:
        d = b['card']
        old = rank9(b['rank'])
        E,q,hold = check_actual(d,old)
        assert d['n'] == 39 and len(E) in {205,210}
        pair = d['support']
        assert all(len(s) == 8 and set(hold) <= set(s) <= set(range(37)) for s in pair)
        assert E-old == ({(37,38)} | {edge(v,u) for v,s in zip((37,38),pair) for u in s})
        w = d['lost']
        fine(w,old,37)
        ss = alpha(w,pair)
        assert len(ss)==2 and len(ss[0])==1 and ss[0]==ss[1]
        print(f'39/{len(E)}: smaller transfer with both tips and probes in a real rank-nine core')

    for r in json.loads((ROOT/'forest_escape.json').read_text()):
        n=r['n']; w=r['word']; E={tuple(e) for p in r['pages'] for e in p}
        x,y=r['held']
        assert (x,y) in E
        fine(w,E,n)
        count=0
        for B0 in r['blocks']:
            k=1+max(max(f) for f in B0)
            N=[set() for _ in range(n,k)]
            for u,v in B0:
                if u<n:
                    N[v-n].add(u)
            assert all(len({w[u] for u in s}) <= 7 for s in N)
            count+=len(N)
        print(f'{n} old sites: one nine-word leaves at least two hues at all {count} readers in {len(r["blocks"])} blocks')


if __name__ == '__main__':
    main()
