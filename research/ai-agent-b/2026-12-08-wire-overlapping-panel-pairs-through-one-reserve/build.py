"""Literal scalable chain from body-overlapped panel pairs and a single shared reserve root."""
import argparse,itertools as it,json
from pathlib import Path
import networkx as nx
def e(u,v):return min(u,v),max(u,v)
def E(L):return {e(*f)for f in L}
def G(n,F):
 g=nx.Graph();g.add_nodes_from(range(n));g.add_edges_from(F);return g
def make(q,m,word):
 assert m>=2
 P0=[E(q['edges_part1']),E(q['edges_part2'])];n=22*m+1
 assert q['roots'][1]==1
 U=[u for u in range(23)if u!=1]; X=q['outputs']
 maps=[dict(zip(U,range(1+22*k,23+22*k)))|{1:0}for k in range(m)]
 P=[set().union(*(E((f[u],f[v])for u,v in L)for f in maps))for L in P0]
 seams={e(maps[j][X[1][0]],maps[(j+1)%m][X[0][0]])for j in range(m)}
 P[1]|=seams
 Z=[(f[u],f[v])for f in maps for u,v in X]
 assert len(P[0])==60*m and len(P[1])==59*m and not P[0]&P[1]
 L=[]
 for F in P:
  z,B=nx.check_planarity(G(n,F));assert z
  R=[list(B.neighbors_cw_order(u))for u in range(n)]
  L.append(R)
 ds={}
 for A in [set(),{0},{1},set(range(0,2*m,2)),set(range(1,2*m,2))]:
  assert all((v+1)%(2*m)not in A for v in A)
  w=[1]+[-1]*(n-1)
  for k,p in enumerate(maps):
   t=''.join('1'if 2*k+i in A else'0'for i in (0,1))
   for i,h in enumerate(word[t]):w[p[i]]=h
  assert set(w)<=set(range(9)) and all(w[u]!=w[v]for u,v in set.union(*P))
  assert {i for i,(u,v)in enumerate(Z)if w[u]==w[v]}==A
  ds[' '.join(map(str,sorted(A)))]=w
 return dict(n=n,edges_part1=sorted(P[0]),edges_part2=sorted(P[1]),rotations=L,root=0,parent_pairs=m,actual_outer_cycle=Z,controls=ds)
def main():
 here=Path(__file__).resolve().parent
 p=argparse.ArgumentParser();p.add_argument('--pairs',type=int,nargs='+',default=[2,3,4,8,16]);p.add_argument('--out',type=Path);a=p.parse_args()
 q=json.loads((here.parent/'2026-12-08-overlap-a-real-private-seat-in-As-reserve-panels/two-panels-23-118.json').read_text())
 P=[E(q['edges_part1']),E(q['edges_part2'])];m=23;tip=[q['roots'][1],*[i[0]for i in q['outputs']]]
 C=P[1]|{e(v,m)for v in tip};assert nx.check_planarity(G(24,C))[0]
 word=json.loads((here/'local-port-words.json').read_text())
 assert set(word)=={'00','01','10'}
 for t,w in word.items():
  assert len(w)==23 and all(0<=h<9 for h in w)
  assert all(w[u]!=w[v]for u,v in P[0]|P[1])
  assert [w[v]for v in q['roots']]==[0,1]
  for j,(x,y) in enumerate(q['outputs']):
   assert [w[x],w[y]]==([1,1]if t[j]=='1'else[2+j,0])
 if a.out:a.out.mkdir(parents=True,exist_ok=True)
 for m0 in a.pairs:
  Z=make(q,m0,word)
  if a.out:(a.out/f'overlapped-cycle-{m0}-pairs.json').write_text(json.dumps(Z,separators=(',',':')))
  print('real overlapped ring',m0,Z['n'],len(Z['edges_part1']),len(Z['edges_part2']))
if __name__=='__main__':main()
