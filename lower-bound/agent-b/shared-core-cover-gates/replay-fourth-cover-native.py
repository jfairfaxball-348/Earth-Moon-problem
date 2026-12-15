"""Verify the literal native split and two fundamentally different excluded keys."""
import json,sys,networkx as nx
from pathlib import Path
import itertools as I
b,g=(json.loads(Path(f).read_text())for f in sys.argv[1:3])
n=g['n'];E=set(map(tuple,g['edges']));V=set(g['core']);S=g['groups']
B=sorted(set(range(n))-V)
P,Q=[[set(map(tuple,p))for p in k['pages']]for k in (b,g)]
assert n==25 and len(E)==121 and len(V)==15 and len(S)==4
assert E==Q[0]|Q[1] and not Q[0]&Q[1] and list(map(len,Q))==[60,61]
assert all(nx.check_planarity(nx.Graph(sorted(p)))[0]for p in Q)
assert [{e for e in p if e[1]<22}for p in Q]==P
assert max(map(len,nx.find_cliques(nx.Graph(sorted(E)))))==7
old={e for e in E if set(e)<=V};A={u:{v for v in B if tuple(sorted((u,v)))in E}for u in V}
assert all(all(len(a&set(s))==1 for s in S)for a in A.values())
def proper(w,D):
 assert len(w)==n and set(w)<=set(range(9)) and all(w[u]!=w[v]for u,v in D)
proper(g['word9'],E)
def guardword(key):
 q=dict(zip(B,key,strict=True));assert all(q[u]!=q[v]for u,v in E if u in q and v in q)
 return q
q=guardword(g['witness'])
assert all(len({q[v]for v in s})>=2 for s in S)
assert set.intersection(*[{q[v]for v in a}for a in A.values()])=={0,1}
assert len(g['omit_group_lifts'])==4
for s,w in zip(S,g['omit_group_lifts'],strict=True):
 assert all(w[u]==q[u]for u in set(B)-set(s))
 proper(w,{e for e in E if set(e).isdisjoint(s)})
print('All four nonmonochromatic groups are essential for their sitewise-covered exclusion.')
q=guardword(g['extra_pattern'])
assert set.intersection(*[{q[v]for v in a}for a in A.values()])=={0}
adj={u:{z for z in V if tuple(sorted((u,z)))in old}for u in V}
used=sum(1<<k for k in set(q.values()));allbits=(1<<9)-1
L={u:allbits^sum(1<<k for k in {q[v]for v in a})for u,a in A.items()}
nodes=0
def search(L,used):
 global nodes
 nodes+=1
 if not L:return True
 u=min(L,key=lambda u:(L[u].bit_count(),-len(adj[u]),u))
 candidates=L[u]&used
 unused=L[u]&~used
 if unused:candidates|=unused&-unused
 while candidates:
  c=candidates&-candidates;candidates^=c
  R={v:(d&~c if v in adj[u]else d)for v,d in L.items()if v!=u}
  if all(R.values()) and search(R,used|c):return True
 return False
assert not search(L,used)
print('Second key excludes despite exactly one covered hue; exhausted list-colouring nodes:',nodes)
if len(sys.argv)>3 and sys.argv[3]=='--census':
 def rgs(prefix,step):
  if step==len(B):
   yield prefix;return
  for k in range(min(9,2+max(prefix,default=-1))):
   yield from rgs(prefix+(k,),step+1)
 cuts=[0,0,0,0]
 bb=[(B.index(u),B.index(v))for u,v in E if u in B and v in B]
 for z in rgs((),0):
  if any(z[u]==z[v]for u,v in bb):cuts[0]+=1;continue
  q=dict(zip(B,z))
  N=[{q[v]for v in a}for a in A.values()]
  if len(set.intersection(*N))>=2:cuts[2]+=1;continue
  L={u:allbits^sum(1<<k for k in a)for u,a in zip(A,N)}
  cuts[1 if search(L,sum(1<<k for k in set(z))) else 3]+=1
 assert cuts==[81231,32548,1933,262]
 print('Complete boundary census: comparison-forbidden, lifts, covers >=2, extra exclusions:',cuts)
nn={e for e in I.combinations(B,2)if e not in E}
seen=set()
for z in g['single_repeat_lifts']:
 e=tuple(z['pair'])
 assert e in nn and e not in seen
 w=z['word'];proper(w,E)
 assert {p for p in I.combinations(B,2)if w[p[0]]==w[p[1]]}=={e}
 seen.add(e)
assert seen==nn and len(nn)==39
print('Every missing boundary pair supports a nine-word with that sole repeated boundary hue.')
