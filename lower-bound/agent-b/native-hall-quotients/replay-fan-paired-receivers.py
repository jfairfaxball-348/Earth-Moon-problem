"""Run with reader-triangle.json compact-active-core.json fan-paired-receivers.json."""
from pathlib import Path
from itertools import combinations
import json,sys,networkx as nx
f,b,g=[json.loads(Path(p).read_text())for p in sys.argv[1:]]
old=f['n'];assert old==31 and g['n']==33
E={tuple(e)for e in f['edges']}
D={tuple(e)for e in g['edges']}
P,Q=[[set(map(tuple,p))for p in j['pages']]for j in (f,g)]
assert all(a<=z for a,z in zip(P,Q))
assert Q[0]|Q[1]==D and not Q[0]&Q[1] and list(map(len,Q))==[85,85]
assert all(nx.check_planarity(nx.Graph(sorted(p)))[0]for p in Q)
assert max(map(len,nx.find_cliques(nx.Graph(D))))==7
assert len(g['taps'])==2 and all(len(set(s))==10 and min(s)>=0 and max(s)<old for s in g['taps'])
assert D==E|{(a,old+i)for i,s in enumerate(g['taps'])for a in s}
assert len(g['word9'])==33 and set(g['word9'])==set(range(9))
assert all(g['word9'][u]!=g['word9'][v]for u,v in D) and g['status']=='CONTROL'
for w,expected in zip(g['contrasts'],[(0,2),(1,0),(2,1)],strict=True):
    assert len(w)==31 and all(0<=v<9 for v in w) and all(w[u]!=w[v]for u,v in E)
    assert all(len({w[m[v]]for v in b['ports']})==3 for m in f['maps'])
    counts=tuple(9-len({w[v]for v in s})for s in g['taps'])
    assert counts==expected
print('33/170 [85+85] K8-free control; both degree-ten attachments independently reject live three-hue words.')
# Exact re-embedding test: a fresh star must fit in the face, and smaller
# subsets must fit if a larger set does. NetworkX therefore needs only
# test extensions of the joint-cofacial sets already found.
joint=[()]
for size in range(1,5):
    joint=[V+(u,) for V in joint for u in range(V[-1]+1 if V else 0,old)
           if all(nx.check_planarity(nx.Graph(sorted(p|{(v,old)for v in V+(u,)})))[0]for p in P)]
assert joint==[]
print('No four host sites jointly cofacial in the inherited two-page partition, allowing re-embedding.')
