"""Run with Agent A's pinned #1427 critical-coupled.json and the subdivision packet."""
from itertools import product
from pathlib import Path
import json,sys,networkx as nx

a,b=(json.loads(Path(p).read_text())for p in sys.argv[1:])
E,F=({tuple(e)for e in g['edges']} for g in (a,b))
P,Q=([set(map(tuple,p))for p in g['pages']]for g in (a,b))
assert a['n']==39 and b['n']==40 and len(F)==219 and b['status']=='CONTROL'
assert list(map(len,Q))==[109,110] and Q[0]|Q[1]==F and not Q[0]&Q[1]
assert all(nx.check_planarity(nx.Graph(sorted(p)))[0]for p in Q)
assert max(map(len,nx.find_cliques(nx.Graph(sorted(F)))))==7
S=b['third_taps'];assert len(set(S))==7 and all(0<=v<37 for v in S)
e=(37,38);assert e in E
assert [s-{e}for s in P]==[{p for p in s if max(p)<39}for s in Q]
assert F==(E-{e})|{(u,39)for u in [*S,37,38]}
assert (37,39) in Q[0] and (38,39) in Q[0]
U=set(range(9))
def lists(w):
    assert len(w)==37 and set(w)==U
    assert all(w[u]!=w[v]for u,v in E if v<37)
    return [U-{w[v]for v in s}for s in [*a['taps'],S]]
w=b['blocked'];L=lists(w)
assert list(map(len,L))==[1,1,2] and L[0]!=L[1] and L[2]==L[0]|L[1]
assert not any(z not in (x,y)for x,y,z in product(*L))
assert all(w[u]!=w[v]for u,v in E if v<37)
q=w+[min(s)for s in L[:2]];assert all(q[u]!=q[v]for u,v in E)
w=b['word9'];assert len(w)==40 and set(w)==U and all(w[u]!=w[v]for u,v in F)
assert w[:37]==a['coincidence']
L=lists(w[:37]);assert L[0]==L[1] and len(L[0])==1
print('40/219 [109+110]; edge and path on the same critical donor have incomparable nine-word projections.')
