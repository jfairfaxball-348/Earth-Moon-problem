"""Independent bitset replay. Python 3.10+; no solver dependencies."""
import gzip
import itertools as it
import json
from collections import Counter, defaultdict
from pathlib import Path

D = Path(__file__).resolve().parent
a = json.loads(gzip.decompress(D.joinpath('input.json.gz').read_bytes()))
r = a['root']
E = sorted({tuple(e) for page in r['old_pages'] for e in page})
V = set(range(21))
assert len(E) == 99 and all(0 <= u < v < 21 for u, v in E)
l, m = map(set, r['split'])
x = r['a']
shared = set.intersection(*(set(e) for e in r['cross']))
assert len(shared) == 1
y, = shared
assert x != y and l.isdisjoint(m) and l | m == V - {x}
l.discard(y)
m.discard(y)
assert l and m and not any((u in l and v in m) or (u in m and v in l) for u,v in E)
def links(e, S, T):
    u,v = e
    return (u in S and v in T) or (u in T and v in S)

f = sorted({tuple(sorted((u,v))) for u in l for v in m} - set(E))
A = [(e,g) for e,g in it.combinations(f,2) if set(e).isdisjoint(g)]
N = len(A)
ALL = (1<<N)-1
cuts = []
for S,T in a['vertex_cuts']:
    S,T = set(S),set(T)
    assert S and T and S.isdisjoint(T) and S|T <= V and len(S|T) >= 18
    eold = 0
    for i,e in enumerate(E):
        if links(e,S,T):
            eold |= 1 << i
    violated = sum(1<<j for j,(e,g) in enumerate(A) if not (links(e,S,T) or links(g,S,T)))
    cuts.append((eold,violated))

P = defaultdict(int)
for c in a['palettes']:
    assert len(c) == 21 and all(type(v) is int and 0 <= v < 8 for v in c)
    b = tuple(i for i,(u,v) in enumerate(E) if c[u] == c[v])
    if len(b) <= 2:
        ok = {e for e in f if c[e[0]] != c[e[1]]}
        P[b] |= sum(1<<j for j,(e,g) in enumerate(A) if e in ok and g in ok)

C = Counter()
for i,j in it.combinations(range(len(E)),2):
    deleted = (1<<i)|(1<<j)
    w = 0
    for nonzero, violated in cuts:
        if nonzero & ~deleted == 0:
            w |= violated
    C['cut'] += w.bit_count()
    live = ALL & ~w
    good = P[()] | P[i,] | P[j,] | P[i,j]
    C['palette'] += (live & good).bit_count()
    live &= ~good
    if not live:
        continue
    adj = [0]*22
    for k,(u,v) in enumerate(E):
        if k not in (i,j):
            adj[u] |= 1<<v
            adj[v] |= 1<<u
    while live:
        bit = live & -live
        live ^= bit
        B = adj[:]
        for u,v in A[bit.bit_length()-1]:
            B[u] |= 1<<v
            B[v] |= 1<<u
        if min(x.bit_count() for x in B[:21]) < 5:
            C['degree'] += 1
            continue
        for u in range(21):
            B[u] |= 1<<21
            B[21] |= 1<<u
        for u in range(22):
            if any(B[u]>>v & 1 and (B[u]&B[v]).bit_count() < 2 for v in range(u+1,22)):
                C['thin'] += 1
                break
        else:
            raise AssertionError((i,j,A[bit.bit_length()-1]))
assert N == 3240
assert sum(C.values()) == 4851*N
assert dict(C) == dict(cut=408134,palette=15293378,thin=15728)
print('all', 4851*N, 'labelled pairs covered', dict(C))
