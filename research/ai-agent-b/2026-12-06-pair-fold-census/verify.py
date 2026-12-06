"""Independently recheck every terminal named fold receipt with NetworkX."""
import argparse,collections,gzip,itertools as it,json
from pathlib import Path
import networkx as nx

def par(n,L):
  G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(L)
  return nx.check_planarity(G)[0]
def E(L):return set(map(tuple,L))
def fold(W,u,v):
  def image(w):return u if w==v else w
  return {tuple(sorted((image(x),image(y)))) for x,y in W}

def main():
  D=Path(__file__).resolve().parent;S=collections.Counter()
  all_rows=[]
  for f in sorted(D.glob('evidence-*.json.gz')):
    all_rows.extend(json.loads(gzip.decompress(f.read_bytes())))
  assert len(all_rows)==len({x['source'] for x in all_rows})==34
  for H in all_rows:
    n=H['n'];P=[E(Q) for Q in H['base']]
    assert not P[0]&P[1] and all(par(n,Q) for Q in P)
    seen=set();bank=H['palettes'];orig=P[0]|P[1]
    for u,v,z,*args in H['records']:
       assert 0<=u<v<n and (u,v) not in orig and (u,v) not in seen
       seen.add((u,v));Q=[fold(W,u,v) for W in P];F=Q[0]|Q[1];W=Q[0]&Q[1];B=[L-W for L in Q]
       if z=='nine':
          c=bank[args[0]]
          assert len(c)==n and all(0<=w<9 for w in c) and all(c[x]!=c[y] for x,y in F)
       elif z=='fixed_page_nonplanar':
          j,L=args;A=E(L)
          assert A<=B[j] and not par(n,A)
       elif z=='single_shared_edge_impossible':
          e,X=args;e=tuple(e)
          assert e in W and len(X)==2
          for j,L in enumerate(X):
             A=E(L);assert A<=B[j]|{e} and not par(n,A)
       else:assert z.startswith('unresolved')
       S[z]+=1
    if H['state']=='complete':
      assert len(seen)==n*(n-1)//2-len(orig)
      assert all(not record[2].startswith('unresolved') for record in H['records'])
      S['complete_families']+=1
    else:S['partial_families']+=1
  assert dict(S)=={'nine':5566,'fixed_page_nonplanar':20163,'single_shared_edge_impossible':26,'complete_families':34}
  print(dict(S))
if __name__=='__main__':main()
