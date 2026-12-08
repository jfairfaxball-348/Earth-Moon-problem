"""A native two-pole reserve ring, sharing a private donor hue across every cell."""
import argparse,json
from pathlib import Path
import networkx as nx
def e(u,v):return min(u,v),max(u,v)
def E(L):return {e(*f)for f in L}
def G(n,F):
 g=nx.Graph();g.add_nodes_from(range(n));g.add_edges_from(F);return g
def configure(q,words):
 P=[E(q['edges_part1']),E(q['edges_part2'])];b=q['roots'][1];c=q['shared_private'][0];x0,x1=[out[0]for out in q['outputs']]
 assert e(b,c)in P[0] and e(b,c)not in P[1]
 assert all(e(c,x) in P[0]|P[1]for x in [x0,x1])
 z,rot=nx.check_planarity(G(q['n']+1,P[1]|{e(q['n'],u)for u in [b,c,x0,x1]}));assert z
 h=list(rot.neighbors_cw_order(q['n']));k=h.index(b);cyc=h[k:]+h[:k]
 assert cyc in ([b,x0,c,x1],[b,x1,c,x0]),cyc
 new={}
 for k,w in words.items():
  h=w[c];assert h not in {w[b],w[q['roots'][0]],w[x0],w[x1]} and h>=4
  new[k]=[4 if a==h else h if a==4 else a for a in w]
  assert all(new[k][u]!=new[k][v]for u,v in P[0]|P[1])
  assert new[k][c]==4
 return P,b,c,new
def make(q,words,m):
 assert m>=2
 P,b,c,words=configure(q,words);n=21*m+2
 base=sorted(set(range(23))-{b,c});mapping=[{b:0,c:1}|dict(zip(base,range(2+21*k,23+21*k)))for k in range(m)]
 A=[set().union(*(E((M[u],M[v])for u,v in W)for M in mapping))for W in P]
 X=q['outputs'];choices=[(M[u],M[v])for M in mapping for u,v in X]
 seam={e(mapping[j][X[1][0]],mapping[(j+1)%m][X[0][0]])for j in range(m)}
 A[1]|=seam
 assert not A[0]&A[1] and list(map(len,A))==[59*m+1,59*m]
 R=[]
 for W in A:
  ok,x=nx.check_planarity(G(n,W));assert ok
  x.check_structure();R.append([list(x.neighbors_cw_order(i))for i in range(n)])
 W0=A[0]|A[1];controls={}
 for I in [set(),{0},{1},set(range(0,2*m,2)),set(range(1,2*m,2))]:
  assert all((i+1)%(2*m)not in I for i in I)
  w=[1,4]+[-1]*(n-2)
  for j,M in enumerate(mapping):
   k=''.join('1'if 2*j+x in I else '0'for x in [0,1])
   for u,h in enumerate(words[k]):w[M[u]]=h
  assert all(0<=x<9 for x in w)and all(w[u]!=w[v]for u,v in W0)
  assert {i for i,(u,v)in enumerate(choices)if w[u]==w[v]}==I
  controls[' '.join(map(str,sorted(I)))]=w
 return dict(n=n,edges_part1=sorted(A[0]),edges_part2=sorted(A[1]),rotations=R,common_reserve=0,common_private_pole=1,controls=controls,outputs=choices,pairs=m)
def main():
 here=Path(__file__).resolve().parent
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path)
 p.add_argument('--pairs',type=int,nargs='+',default=[2,3,4,8,16]);a=p.parse_args()
 q=json.loads((here.parent/'2026-12-08-overlap-a-real-private-seat-in-As-reserve-panels/two-panels-23-118.json').read_text())
 words=json.loads((here.parent/'2026-12-08-wire-overlapping-panel-pairs-through-one-reserve/local-port-words.json').read_text())
 port_words=json.loads((here/'x-only-support.json').read_text())
 assert set(port_words)=={'0102','0120','0123'}
 for k,w in port_words.items():
  assert len(w)==q['n'] and all(0<=x<9 for x in w)
  assert all(w[u]!=w[v]for u,v in q['edges'])
  assert ''.join(str(w[u])for u in [1,9,11,21])==k
 if a.out:a.out.mkdir(parents=True,exist_ok=True)
 for m in a.pairs:
  x=make(q,words,m)
  if a.out:(a.out/f'real-two-pole-reserve-ring-{m}.json').write_text(json.dumps(x,separators=(',',':')))
  print('actual two-pole reserve ring',m,x['n'],len(x['edges_part1']),len(x['edges_part2']))
if __name__=='__main__':main()
