"""Verify labelled pages, exact preserved donor, and each strict palette cut."""
import json
from itertools import combinations, product
from pathlib import Path
from runpy import run_path
import networkx as nx
R=Path(__file__).resolve().parent
donor=R.parent/'2026-12-15-sparse-dual-receivers'/'replay-sparse134.py'
O=run_path(str(donor))['donor']()
def load(n,m):return json.loads((R/f'wide-rank9-{n}-{m}.json').read_text())
d=[load(n,m)for n,m in [(30,148),(31,160),(32,171),(33,180)]]
def edges(d):return {tuple(e)for e in d['edges']}
def pages(d):return [{tuple(e)for e in p}for p in d['pages']]
def proper(w,E,N):
    return len(w)==N and all(0<=c<9 for c in w)and all(w[u]!=w[v]for u,v in E)
def lists(d,w):
    return [set(range(9))-{w[u]for u,v in edges(d)if u<29 and v==j}for j in range(29,d['n'])]
def outer(d):return {e for e in edges(d)if e[0]>=29}
def extend(L,E):
    return any(all(w[u-29]!=w[v-29]for u,v in E)for w in product(*L))
lengths=[[71,77],[76,84],[83,88],[88,92]]
changes=[{(2,8),(5,10),(15,18)},{(15,30)},{(2,8)}]
for i,A in enumerate(d):
    E=edges(A);P=pages(A);n=A['n']
    assert n==30+i and not P[0]&P[1] and P[0]|P[1]==E
    assert list(map(len,P))==lengths[i] and len(E)==sum(lengths[i])
    assert {e for e in E if e[1]<29}==O and proper(A['word9'],E,n)
    for p,r in zip(P,A['rot']):
        g=nx.Graph();g.add_nodes_from(range(n));g.add_edges_from(p)
        assert nx.check_planarity(g)[0]
        H=nx.PlanarEmbedding();H.set_data(dict(enumerate(r)));H.check_structure()
        assert {tuple(sorted(e))for e in H.edges}==p
    assert all(len(q)<8 for q in nx.find_cliques(nx.Graph(sorted(E))))
    if i:
        old=d[i-1]
        assert {e for e in E if e[1]<n-1}==edges(old)
        assert {e for e in P[0]if e[1]<n-1}^pages(old)[0]==changes[i-1]
assert [outer(x)for x in d]==[set(),{(29,30)},set(combinations(range(29,32),2)),set(combinations(range(29,32),2))|{(30,32),(31,32)}]
w=d[0]['literal_blocked']
assert proper(w,O,29)and lists(d[0],w)==[set()]
w=d[1]['bridge_only_witness']
assert proper(w,O,29)and lists(d[1],w)==[{4},{4}]
assert extend(lists(d[1],w),set())and not extend(lists(d[1],w),outer(d[1]))
w=d[2]['minimal_triangle_word']
assert proper(w,O,29)and lists(d[2],w)==[{4},{4,6},{4,6}]
assert not extend(lists(d[2],w),outer(d[2]))
assert all(extend(lists(d[2],w),outer(d[2])-{e})for e in outer(d[2]))
w=d[3]['list_blocked']
assert proper(w,O,29)and lists(d[3],w)==[{8},{4,8},{4,7,8},{4,7}]
assert extend(lists(d[2],w),outer(d[2]))and not extend(lists(d[3],w),outer(d[3]))
assert all(extend(lists(d[3],w),outer(d[3])-{e})for e in [(30,32),(31,32)])
print('Verified four explicit splits and nine-words, one empty list, a pure bridge cut, a pure triangular cut, and a genuinely joint two-edge diamond cut.')
