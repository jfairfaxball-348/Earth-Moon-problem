"""Generate a necessary-face CNF for each of the 15 symmetry classes.
Use e.g. a proof-producing DIMACS SAT solver and a separate RUP/DRAT checker.
The original local trace archive is separate; this generator is a transcription.
"""
import itertools as it,json
from pathlib import Path
import networkx as nx
root=Path(__file__).resolve().parent
q=json.loads((root/'partial137.json').read_text());E=set(map(tuple,q['edges']));V=set(range(q['n']));G=nx.Graph(sorted(E))
A={16,17,19,20,25};S={6,10,11,18,23};B=V-A-S
assert len(V)==26 and len(E)==143 and len(A)==len(S)==5
assert all(G.has_edge(u,v) for u,v in it.combinations(A,2))
assert all(G.has_edge(u,v) for u in A for v in S)
assert set(map(lambda e:tuple(sorted(e)),G.subgraph(S).edges))=={(6,18),(6,23),(18,23),(10,11),(10,23),(11,23)}
cuts=[(A,S,B),({12,13,14,15},{3,4,5,21,22,24},V-{12,13,14,15,3,4,5,21,22,24}),({3,4,5,12,13,14,15},{7,8,9,21,22,24},V-{3,4,5,12,13,14,15,7,8,9,21,22,24}),({6,16,17,18,19,20,25},{7,8,9,10,11,23,24},V-{6,16,17,18,19,20,25,7,8,9,10,11,23,24})]
for a,s,b in cuts:
 assert a and b and not a&s and not a&b and not s&b and a|s|b==V
 assert not any(G.has_edge(u,v) for u in a for v in b)
groups=[[0,1,2],[3,4,5],[6,18],[7,8,9],[10,11],[12,13,14,15],[16,17,19,20,25],[21,22],[23],[24]]
assert sorted(sum(groups,[]))==sorted(V)
for g in groups:
 for u,v in it.combinations(g,2):assert set(G[u])-{v}==set(G[v])-{u}
reps=[]
for i,a in enumerate(groups):
 for j,b in enumerate(groups[i:],i):
  if i==j and len(a)<2:continue
  u,v=a[0],b[0 if i!=j else 1]
  if ({u,v}&A) or {u,v}<=S:reps.append(tuple(sorted((u,v))))
assert len(reps)==15
assert sum(1 for e in it.combinations(V,2) if set(e)&A or set(e)<=S)==125
class CNF:
 def __init__(self):self.cl=[];self.var={};self.n=0;self.true=self.v('TRUE');self.add([self.true])
 def v(self,k=None):
  if k is not None and k in self.var:return self.var[k]
  self.n+=1
  if k is not None:self.var[k]=self.n
  return self.n
 def add(self,c):
  s=set(c)
  if self.true in s or any(-x in s for x in s):
   if s=={self.true} and not self.cl:self.cl.append([self.true])
   return
  s.discard(-self.true);self.cl.append(sorted(s,key=lambda x:(abs(x),x)))
 def build(self,extra):
  F=E|{extra};H=nx.Graph(sorted(F));P=sorted(F);T=[t for t in it.combinations(sorted(V),3) if all(e in F for e in it.combinations(t,2))];inc={e:[t for t in T if set(e)<=set(t)] for e in P}
  def en(p,e):
   if e==extra:return self.true if e in E or p==0 else -self.true
   v=self.v(('e',e));return v if p==0 else -v
  for e in P:
   if e!=extra:en(0,e)
  def tn(p,t):return self.v(('t',p,t))
  for p in (0,1):
   for t in T:tn(p,t)
   for e in P:
    x=en(p,e);ts=[tn(p,t) for t in inc[e]]
    if len(ts)<2:self.add([-x]);continue
    for t in ts:self.add([-t,x])
    for z in it.combinations(ts,3):self.add([-t for t in z])
    for t in ts:self.add([-x]+[s for s in ts if s!=t])
   for u in V:
    vs=[en(p,e) for e in P if u in e]
    for a,b in it.combinations(vs,2):self.add([v for v in vs if v not in (a,b)])
   for a,s,b in cuts:
    if extra not in E and p==0 and ((extra[0] in a and extra[1] in b) or (extra[1] in a and extra[0] in b)):continue
    HH=H.subgraph(s).copy()
    if extra not in E and p==1 and HH.has_edge(*extra):HH.remove_edge(*extra)
    cyc=[]
    for c in nx.simple_cycles(HH,length_bound=len(s)):
     if len(c)<3:continue
     v=self.v();cyc.append(v)
     for u,w in zip(c,c[1:]+c[:1]):self.add([-v,en(p,tuple(sorted((u,w))))])
    self.add(cyc)
   for u in V:
    for a,b,c in it.combinations(sorted(H[u]),3):
     if not all(H.has_edge(x,y) for x,y in [(a,b),(a,c),(b,c)]):continue
     fs=[tn(p,tuple(sorted(t))) for t in [(u,a,b),(u,a,c),(u,b,c)]]
     for v in H[u]:
      if v not in (a,b,c):self.add([-x for x in fs]+[-en(p,tuple(sorted((u,v))))])
  if extra in E:self.add([en(0,next(e for e in P if e!=extra))])
  return self
if __name__=='__main__':
 for extra in reps:
  c=CNF().build(extra);p=root/('cnf-%d-%d.cnf'%extra)
  p.write_text(f'p cnf {c.n} {len(c.cl)}\n'+'\n'.join(' '.join(map(str,cl))+' 0' for cl in c.cl)+'\n')
  print(extra,c.n,len(c.cl))
