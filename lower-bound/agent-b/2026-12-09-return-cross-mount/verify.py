"""Independent input/rotation/colour audit of the jointly mounted A+B board."""
import itertools
import json
from pathlib import Path

import networkx as nx

directory = Path(__file__).resolve().parent
A = json.loads((directory / 'agent-a-24-126.json').read_text())
with_b = directory.parent / '2026-12-09-handoff' / '33-170-alias.json'
B = json.loads(with_b.read_text())
J = json.loads((directory / 'joint-55-298.json').read_text())

def edge(a,b):
    return tuple(sorted((a,b)))

def pages(rot):
    return [{edge(u,v)for u,row in enumerate(page)for v in row}for page in rot]

def proper(edges,word):
    return len(set(word)) == 9 and all(0<=c<9 for c in word) and all(word[u]!=word[v] for u,v in edges)

PA = pages(A['rot'])
PB = [set(map(tuple,edges))for edges in B['pages']]
P = [set(map(tuple,edges))for edges in J['pages']]
M = {int(k):v for k,v in J['bmap'].items()}
assert set(M)==set(range(33)) and len(set(M.values()))==33
roota,rootb=J['shared_a'],J['shared_b']
assert [(i,M[i])for i in rootb]==list(zip(rootb,roota))
assert set(M.values()) & set(range(24)) == set(roota)
assert set(M.values()) | set(range(24)) == set(range(55))
MB = [{edge(M[a],M[b])for a,b in page}for page in PB]
assert (PA[0]|PA[1])&(MB[0]|MB[1])=={edge(*roota)}
links=[(i,tuple(ed)) for i,ed in J['cross']]
for i in (0,1):
    assert P[i] == PA[i]|MB[i]|{ed for p,ed in links if p==i}
assert not P[0]&P[1] and list(map(len,P))==[147,151]
assert pages(J['rotations']) == P
for i in (0,1):
    emb=nx.PlanarEmbedding()
    emb.set_data(dict(enumerate(J['rotations'][i])))
    emb.check_structure()
    assert set(P[i]) == {edge(*e) for e in emb.edges}
    assert nx.check_planarity(nx.Graph(P[i]))[0]
E=P[0]|P[1]
assert len(J['word'])==55 and proper(E,J['word'])
# The induced Agent A frame rejects eight colours without a solver.
assert set(itertools.combinations(range(8),2)) <= E
for clone,gate,hue in [(9,11,1),(10,12,2)]:
    assert all((a,clone)in E for a in range(8)if a!=hue)
    assert all((a,gate)in E for a in range(8)if a not in {0,hue})
    assert (clone,gate) in E
assert (11,12) in E

for (i,ed),w in zip(links,J['ablations'],strict=True):
    assert proper(E-{ed},w) and w[ed[0]]==w[ed[1]]

aw=A['word'];bw=next(iter(B['words'].values()))
a0=[aw[a] for a in roota];b0=[bw[b] for b in rootb]
assert len(set(a0))==len(set(b0))==2
inv={r:b for b,r in M.items()}
remaining_a=sorted(set(range(9))-set(a0))
remaining_b=sorted(set(range(9))-set(b0))
seen=0
for p in itertools.permutations(remaining_a):
    trans=dict(zip(b0,a0))|dict(zip(remaining_b,p))
    seen+=all(aw[a]!=trans[bw[inv[b]]]for _,(a,b)in links)
assert seen == J['admitted'] == 3216
# All cross endpoints are adjacent to both roots on their own side.
# Therefore they speak only of free hues; fewer than seven entries
# cannot hit every perfect matching of the free 7 by 7 palette square.
assert all(all(edge(a,r)in PA[0]|PA[1]for r in roota) and
           all(edge(inv[b],r)in PB[0]|PB[1]for r in rootb)
           for _,(a,b)in links)
print("55/298, explicit 147+151 planar split, exactly nine, three individual ablations, 3216/5040 transports.")

K=json.loads((directory/'anchored-55-297.json').read_text())
M={int(k):r for k,r in K['bmap'].items()}
assert set(M)==set(range(33)) and len(set(M.values()))==33
assert set(M.values())&set(range(24))==set(K['pa'])
assert [M[x]for x in K['pb']]==K['pa']
MB=[{edge(M[u],M[v])for u,v in p}for p in PB]
old=[set(map(tuple,p))for p in K['old']]
Q=[set(map(tuple,p))for p in K['pages']]
assert set.union(*PA).isdisjoint(set.union(*MB))
assert old==[PA[i]|MB[i]for i in (0,1)]
i,contact=K['added'];contact=tuple(contact)
assert Q==[p|({contact} if j==i else set())for j,p in enumerate(old)]
assert not Q[0]&Q[1] and list(map(len,Q))==[145,152]
assert pages(K['rotations'])==Q
for j in (0,1):
    emb=nx.PlanarEmbedding()
    emb.set_data(dict(enumerate(K['rotations'][j])))
    emb.check_structure()
    assert nx.check_planarity(nx.Graph(Q[j]))[0]
E=set.union(*Q)
assert set.union(*PA) <= E  # Retain the independently checked eight-colour obstruction above.
p,q,h=K['ports']
assert contact==edge(p,q) and len({p,q,h})==3
assert set(K['modes'])=={'00','01','10'}
tests=B['old']+B['comparisons']
for key,w in K['modes'].items():
    assert len(w)==55 and proper(E,w)
    assert all(w[M[a]]!=w[M[b]]for a,b in tests)
    assert key==f"{int(w[p]==w[h])}{int(w[q]==w[h])}"
w=K['lost_word']
assert len(w)==55 and proper(E-{contact},w) and w[p]==w[q]==w[h]
assert all(w[M[a]]!=w[M[b]]for a,b in tests)
print("55/297, literal anchored comparison, exactly three flag modes with all six B tests.")
