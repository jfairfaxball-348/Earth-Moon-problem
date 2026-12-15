"""Usage: replay-lean-third-class-cut.py A1436-double-mixed.json packet.json"""
from pathlib import Path
import itertools as I,json,sys,networkx as nx
b,g=(json.loads(Path(f).read_text())for f in sys.argv[1:])
def edges(g):return {tuple(e)for e in g['edges']}
E,F=edges(b),edges(g);P,Q=[[set(map(tuple,p))for p in z['pages']]for z in (b,g)]
assert (b['n'],len(E),g['n'],len(F))==(39,203,40,212)
assert Q[0]|Q[1]==F and not Q[0]&Q[1] and list(map(len,Q))==[105,107]
assert all(nx.check_planarity(nx.Graph(sorted(p)))[0]for p in Q)
assert [{e for e in p if e[1]<39}for p in Q]==P and g['transfers']==[]
assert g['status']=='CONTROL'
def word(w,n,E):
 assert len(w)==n and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in E)
def exact(w,S):
 return [{u for u in range(37)if w[u]==w[t[0]]} for t in S]==list(map(set,S))
def structural(q,S,t,row):
 assert len(set(q))==len(q)==9-len(S) and len(t)==len(S)
 assert set(I.combinations(sorted(q),2))<=E and set(q).isdisjoint(set.union(*map(set,S)))
 assert all(v in s for v,s in zip(t,S)) and set(q)|set(t)==set(row)
 assert all(set(a).isdisjoint(c)for a,c in I.combinations(S,2))
word(g['word9'],40,F);word(g['blocked'],39,E)
K,T,S=g['clique'],g['tails'],g['classes']
assert exact(g['blocked'],S)
row=sorted(u for u,v in F if v==39);assert len(row)==9 and max(row)<37 and F==E|{(u,39)for u in row}
structural(K,S,T,row)
assert max(map(len,nx.find_cliques(nx.Graph(sorted(F)).subgraph(row))))==6
assert len(g['pair_lifts'])==3
for j,w in enumerate(g['pair_lifts']):
 word(w,40,F);assert exact(w,[s for i,s in enumerate(S)if i!=j])
assert len(g['old_cut_lifts'])==len(b['cuts'])==2
for cut,w in zip(b['cuts'],g['old_cut_lifts']):
 j=cut['row'];R=b['taps'][j];Z=cut['clique'];S0=cut['classes']
 tail=[next(u for u in set(R)-set(Z)if u in a)for a in S0]
 structural(Z,S0,tail,R)
 word(w,40,F-{(u,37+j)for u in R});assert exact(w,S0)
print('40/212 [105+107], all three exact cuts have witnesses that lift across the other two; new cut is minimal in its three classes.')
