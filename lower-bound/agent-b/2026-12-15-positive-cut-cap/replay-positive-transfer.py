"""Verify two native positive-transfer assemblies and their exact scoped claims."""
from itertools import combinations, product
from pathlib import Path
import json
import networkx as nx

ROOT = Path(__file__).resolve().parent
DONOR = ROOT.parent / '2026-12-15-critical-ternary-carriers'

def load(path):
    return json.loads(path.read_text())

def edge(a, b):
    return tuple(sorted((a, b)))

def pairs(edges):
    return set(map(tuple, edges))

def colour(w, n, E):
    assert len(w) == n and all(isinstance(c, int) and 0 <= c < 9 for c in w)
    assert all(w[a] != w[b] for a, b in E)

def verify(d, size, layers):
    n, E = d['n'], pairs(d['edges'])
    P = list(map(pairs, d['pages']))
    assert (n, len(E)) == size and list(map(len, P)) == layers
    assert sorted(E) == list(map(tuple, d['edges']))
    assert E == P[0] | P[1] and not P[0] & P[1]
    for j, p in enumerate(P):
        assert sorted(p) == list(map(tuple, d['pages'][j]))
        assert all(0 <= a < b < n for a, b in p)
        assert len(d['rot'][j]) == n
        R = nx.PlanarEmbedding()
        R.set_data(dict(enumerate(d['rot'][j])))
        R.check_structure()
        assert {edge(u, v) for u, v in R.edges} == p
    G = nx.Graph(sorted(E))
    assert max(map(len, nx.find_cliques(G))) <= 7
    assert d['status'] == 'CONTROL'
    colour(d['word9'], n, E)
    return E, P

def mapped(p, m):
    return {edge(m[a], m[b]) for a, b in p}

core = load(DONOR / 'critical-donor-17.json')
base = pairs(core['edges'])
# Both K7s omit exactly one hue from a putative eight-word.
# An anchor copies its unique missed clique site or uses the spare.
# To respect each bridge, every anchor must use a spare somewhere.
# Its equality to other anchors in a wing means both use the spare.
A = (0,1,2)
L, R = tuple(range(3, 10)), tuple(range(10, 17))
def wing(U):
    return (set(combinations(A+U, 2)) - {(0,1),(1,2)}
            - set(zip(A,U)))
assert base == wing(L) | wing(R) | set(zip(L[:3],R[:3]))
def equality(S):
    return {f for f in combinations(A, 2) if set(f) <= S}
spare_sets = [{u for u in A if mask >> u & 1} for mask in range(8)
              if mask & 5 != 5]
assert not any(S | T == set(A) and equality(S) == equality(T)
               for S, T in product(spare_sets, repeat=2))

cap = load(ROOT / 'native-eight-cut-positive-cap.json')
Ec, Pc = verify(cap, (18, 91), [45, 46])
T = load(ROOT / 'positive-transfer-module.json')
Et, Pt = verify(T, (19, 91), [45, 46])
F = pairs(T['missing'])
assert F == pairs(cap['missing']) and F <= base and len(F) == 8
assert Ec == (base - F) | {(u, 17) for u in range(17)}
assert T['input_pair'] == [17, 18]
assert all(18 not in e for e in Pt[0]) and all(17 not in e for e in Pt[1])
assert Pt[0] == (Pc[0] - {(1, 17)}) | {(2, 7)}
assert Pt[1] == {edge(18 if a == 17 else a, 18 if b == 17 else b)
                 for a, b in (Pc[1] - {(2, 7)}) | {(1, 17)}}
assert T['word9'][17] != T['word9'][18]
assert all(T['word9'][a] != T['word9'][b] for a, b in F)

B = load(ROOT / 'hard-gap-positive-transfer.json')
Eb, Pb = verify(B, (35, 182), [90, 92])
m = dict(B['map_transfer'])
gap = tuple(B['mount_gap'])
assert sorted(m) == list(range(19)) and len(set(m.values())) == 19
assert gap == (1, 12) and {m[17], m[18]} == set(gap) == set(m.values()) & set(range(18))
assert gap in F and all(not nx.check_planarity(nx.Graph(sorted(p | {gap})))[0] for p in Pc)
assert all(Pb[j] == Pc[j] | mapped(Pt[j], m) for j in (0, 1))
Fb = mapped(F, m)
w = B['word_guard_inactive_all_gaps_distinct']
colour(w, 35, Eb)
assert all(w[a] != w[b] for a, b in Fb | {gap})
assert set(B['active_singletons']) == {','.join(map(str, e)) for e in F}
for k, w in B['active_singletons'].items():
    colour(w, 35, Eb)
    target = edge(*(m[int(v)] for v in k.split(',')))
    assert w[gap[0]] == w[gap[1]]
    assert {e for e in F if w[e[0]] == w[e[1]]} == {gap}
    assert {e for e in Fb if w[e[0]] == w[e[1]]} == {target}

J = load(ROOT / 'reciprocal-positive-transfer.json')
Ej, Pj = verify(J, (34, 180), [89, 91])
m = dict(J['map_second'])
assert sorted(m) == list(range(19)) and len(set(m.values())) == 19
assert set(m.values()) & set(range(19)) == {1,12,17,18}
assert (m[12], m[1], m[17], m[18]) == (17,18,12,1)
for j, seam in enumerate(((12,17),(1,18))):
    second = mapped(Pt[j], m)
    assert Pt[j] & second == {seam}
    assert Pj[j] == Pt[j] | second
a, b = (17,18),(1,12)
slots = [{a}, {b}, F - {b}, mapped(F - {b}, m)]
assert list(map(pairs, J['slots'])) == slots
expected = {''.join(map(str, (u,v,r,s))) for u,v,r,s in product(range(2), repeat=4)
            if (not u or v or r) and (not v or u or s)}
assert set(J['words']) == expected and len(expected) == 12
for z, w in J['words'].items():
    colour(w, 34, Ej)
    assert z == ''.join(str(int(any(w[a] == w[b] for a,b in p))) for p in slots)
print('19/91 transfer; 35/182 hard-gap mount; 34/180 reciprocal loop, 12 exact nine-modes')
