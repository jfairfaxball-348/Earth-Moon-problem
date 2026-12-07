import argparse,hashlib,itertools,json
from pathlib import Path
import networkx as nx
P=Path(__file__).parent
D=json.loads((P/'donors.json').read_text());R=json.loads((P/'receipt.json').read_text())
def graph(n,E):
 g=nx.Graph();g.add_nodes_from(range(n));g.add_edges_from(E);return g
def plan(g):return nx.check_planarity(g)[0]
def implication(n,h,pages):
 I=nx.DiGraph();I.add_nodes_from((v,j) for v in range(n) if v!=h for j in (0,1))
 tests=conflicts=0
 for j,e in enumerate(pages):
  G=graph(n,e)
  for c in nx.connected_components(G.subgraph(set(G)-{h})):
   g=G.subgraph(c|{h}).copy()
   for u,v in itertools.combinations(sorted(c),2):
    if g.has_edge(u,v):continue
    tests+=1;g.add_edge(u,v);ok=plan(g);g.remove_edge(u,v)
    if not ok:
     conflicts+=1;I.add_edge((u,j),(v,1-j));I.add_edge((v,j),(u,1-j))
 return I,tests,conflicts
def contradiction(I):
 return any((v,1-j) in c for c in nx.strongly_connected_components(I) for v,j in c)
def density(t):
 import numpy as np
 A,B=t['central_groups'];scores=[]
 for hasz in (0,1):
  local=[]
  for d in t['donors']:
   n=d['n'];res=d['residual'];adj=[0]*n
   for u,v in d['edges']:adj[u]|=1<<v;adj[v]|=1<<u
   covered=((1<<n)-1)^sum(1<<v for v in res);ec=np.zeros(1<<n,dtype=np.uint8);best={}
   for m in range(1<<n):
    if m:
     bit=m&-m;v=bit.bit_length()-1;p=m^bit;ec[m]=int(ec[p])+(adj[v]&p).bit_count()
    cnt=m.bit_count();rm=sum(1<<j for j,v in enumerate(res) if m>>v&1)
    key=(rm,min(cnt,3));s=int(ec[m])+hasz*(covered&m).bit_count()-6*cnt
    best[key]=max(best.get(key,-100000),s)
   local.append(best)
  c0,c1,c2=local;best=-100000;res=t['donors'][0]['residual'];am=sum(1<<res.index(v) for v in A);bm=sum(1<<res.index(v) for v in B)
  for (cm,cs),s0 in c0.items():
   l1={};l2={}
   for (rm,rs),s in c1.items():l1[rs]=max(l1.get(rs,-100000),s+(cm&am).bit_count()*rm.bit_count())
   for (rm,rs),s in c2.items():l2[rs]=max(l2.get(rs,-100000),s+(cm&bm).bit_count()*rm.bit_count())
   for r1,s1 in l1.items():
    for r2,s2 in l2.items():
     if cs+r1+r2+hasz>=3:best=max(best,s0+s1+s2-6*hasz)
  scores.append(best)
 return max(scores)
def main():
 p=argparse.ArgumentParser();p.add_argument('--density',action='store_true');args=p.parse_args()
 for ns,d in D.items():
  n=int(ns);h=d['proof']['common_hinge'];pages=[set(map(tuple,d[k])) for k in ['edges_part1','edges_part2']];w=d['colouring9']
  assert len(w)==n and not pages[0]&pages[1] and all(w[u]!=w[v] for u,v in pages[0]|pages[1]) and all(plan(graph(n,e)) for e in pages)
  I,t,c=implication(n,h,pages);assert [t,c]==R['pair_counts'][ns] and contradiction(I)
  for path in R['paths'][ns]:assert all(I.has_edge(tuple(u),tuple(v)) for u,v in zip(path,path[1:]))
  print(n,'base implication PASS',flush=True)
  if ns in R['transfer_counts']:
   legal=0
   for j in (0,1):
    for e in sorted(pages[j]):
     F=[set(x) for x in pages];F[j].remove(e);F[1-j].add(e)
     if not plan(graph(n,F[1-j])):continue
     legal+=1;assert contradiction(implication(n,h,F)[0])
   assert legal==R['transfer_counts'][ns];print(n,legal,'single transfers PASS',flush=True)
 for i,name in enumerate(['34-187','44-252','44-249','64-367']):
  t=json.loads((P/f'residual-target-{name}.json').read_text());E=set(map(tuple,t['edges']));n=t['n'];w=t['colouring10'];z=t['z'];A,B=t['central_groups']
  assert hashlib.sha256(json.dumps(t['edges'],separators=(',',':')).encode()).hexdigest()==R['target_edge_sha256'][i]
  assert len(w)==n and set(w)<=set(range(10)) and all(w[u]!=w[v] for u,v in E)
  assert set(A).isdisjoint(B) and set(A+B)==set(t['donors'][0]['residual'])
  expected=set()
  for k,d in enumerate(t['donors']):
   off=d['offset'];m=d['n'];res=set(d['residual']);edges=set(map(tuple,d['edges']))
   if m==21:assert edges==set(map(tuple,D['21']['edges_part1']+D['21']['edges_part2']))
   else:assert m==11 and edges=={(u,v) for u in range(11) for v in range(u+1,11) if u<6 or (v-u)%5 in (1,4)}
   expected|={(off+u,off+v) for u,v in edges}|{(off+u,z) for u in range(m) if u not in res}
   if k:expected|={(u,off+v) for u in (A if k==1 else B) for v in res}
  assert E==expected and max(map(len,nx.find_cliques(graph(n,E))))==8
  if args.density:assert density(t)==t['induced_euler_max_e_minus_6n']
  print(name,'target PASS',flush=True)
if __name__=='__main__':main()
