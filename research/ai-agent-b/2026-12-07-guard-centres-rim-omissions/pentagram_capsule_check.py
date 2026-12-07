"""Find a full rim star on an intact K6-join-C5 and verify each marked receipt."""
import argparse,itertools as it,json
from pathlib import Path
import networkx as nx
from audit_asymmetric_apex import e

def witnesses(E):
 G=nx.Graph(sorted(E));done=set()
 for W in nx.chordless_cycles(G,length_bound=5):
  if len(W)!=5:continue
  C=set.intersection(*(set(G[u])for u in W));C-=set(W)
  if len(C)<7:continue
  C0=G.subgraph(C)
  for Q in nx.find_cliques(C0):
   if len(Q)<6:continue
   for K in it.combinations(sorted(Q),6):
    for v in sorted(C-set(K)):
     k=frozenset(K),frozenset(W),v
     if k not in done:done.add(k);yield dict(core=list(K),rim=W,centre=v)

def check(E,a):
 K=a['core'];W=a['rim'];v=a['centre']
 assert len(K)==len(set(K))==6 and len(W)==len(set(W))==5 and len(set(K)|set(W)|{v})==12
 assert {e(u,w)for u,w in it.combinations(K,2)}<={e(*f)for f in E}
 assert {e(u,w)for u,w in it.product(K+[v],W)}<=E
 assert {e(W[i],W[(i+1)%5])for i in range(5)}<=E
 for b in it.product((0,1),repeat=5):
  assert any(b[i]==b[(i+2)%5] for i in range(5))

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('files',type=Path,nargs='+');p.add_argument('--out',type=Path);a=p.parse_args();d={}
 for f in a.files:
  q=json.loads(f.read_text());q=q.get('target',q);E={e(*f)for f in q['edges']};W=[]
  for s in witnesses(E):
   check(E,s);W.append(s)
  d[f.name]=W;print(f.name,len(W),W[:3],flush=True)
 if a.out:a.out.write_text(json.dumps(d,indent=2)+'\n')
