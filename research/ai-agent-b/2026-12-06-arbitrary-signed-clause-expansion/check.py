"""Build signed clauses by geometric one-vertex attachments; lift any allowed word."""
import argparse,hashlib,itertools,json
from pathlib import Path
import networkx as nx
HERE=Path(__file__).resolve().parent
def edge(u,v):return tuple(sorted((u,v)))
def plane(n,P):
 assert not P[0]&P[1]
 for W in P:
  g=nx.Graph();g.add_nodes_from(range(n));g.add_edges_from(W);ok,R=nx.check_planarity(g)
  assert ok;R.check_structure()
def colour_ok(n,P,c):
 assert len(c)==n and min(c)>=0 and max(c)<9 and all(c[u]!=c[v]for W in P for u,v in W)
def root(r):
 n=r['n'];U=list(map(tuple,r['ports']));P=[set(map(tuple,r[f'edges_part{i}']))for i in (1,2)];E=P[0]|P[1];plane(n,P)
 assert len(set().union(*map(set,U)))==2*len(U)
 W={tuple(w):c for w,c in r['phase_projection']}
 for w,c in W.items():
  colour_ok(n,P,c);assert tuple(int(c[u]==c[v])for u,v in U)==w
 bad=r['bad'];assert set(W)==set(itertools.product((0,1),repeat=len(U)))-{(bad,)*len(U)}
 J={i:i for i in range(n)}
 if 'credit' in r:
  M=r['quotient_map'];Q={edge(M[u],M[v])for u,v in E}
  assert Q=={(u,v)for u,v in itertools.combinations(range(28),2)if (u//4-v//4)%7 in (0,1,6)}
  assert len(Q)==154 and all(any((u-v)%7 in (1,6)for u,v in itertools.combinations(B,2))for B in itertools.combinations(range(7),4))
  assert 28>9*3
  assert {tuple(i for i,u in enumerate(M)if u==v)for v in set(M)}=={U0 for U0 in U}|{(i,)for i,u in enumerate(M)if M.count(u)==1}
 else:
  if bad==1:
   for u,v in U:J[v]=u
   B=sorted(set(J.values()));assert len(B)==10
   assert {edge(J[u],J[v])for u,v in E}==set(itertools.combinations(B,2))
  else:
   assert n==10 and E==set(itertools.combinations(range(n),2))-set(U)
 seam=r.get('seam_index')
 if seam is not None:
  a,b=U[seam]
  assert all(b not in e for e in P[0]) and all(a not in e for e in P[1])
 return dict(n=n,P=P,U=U,bad=bad,words=W,seam=seam)
def leaf_colour(z,x):
 assert x in z['words'];return list(z['words'][x])
def lift(z,x):
 if 'parent' not in z:return leaf_colour(z,tuple(x))
 h=z['parent'];g=z['tile'];b=g['bad'];k=len(g['U'])-1
 Blocks=[tuple(x[i:i+k])for i in range(0,len(x),k)]
 s=tuple(1-b if all(v==b for v in Y)else b for Y in Blocks)
 C=lift(h,s)+[None]*(z['n']-h['n'])
 j=g['seam'];u,v=g['U'][j]
 for M,B,s0 in zip(z['maps'],Blocks,s,strict=True):
  ask=B[:j]+(s0,)+B[j:]
  c=leaf_colour(g,ask);D={c[u]:C[M[u]],c[v]:C[M[v]]}
  assert len(D)==len(set(D.values()))
  q=sorted(set(range(9))-set(D));q2=sorted(set(range(9))-set(D.values()))
  D.update(zip(q,q2,strict=True))
  for y,x0 in enumerate(c):
   cur=D[x0];w=M[y]
   assert C[w] in (None,cur);C[w]=cur
 assert None not in C
 return C
def grow(z,child):
 assert child['bad']==1-z['bad'] and child['seam'] is not None
 n=z['n'];P=[W.copy()for W in z['P']];U=[];maps=[];k=child['seam'];s=child['U'][k]
 for t in z['U']:
  M=dict(zip(s,t,strict=True))
  for u in range(child['n']):
   if u not in M:M[u]=n;n+=1
  for j,W in enumerate(child['P']):P[j]|={edge(M[u],M[v])for u,v in W}
  U.extend(edge(M[u],M[v])for i,(u,v)in enumerate(child['U'])if i!=k)
  maps.append(M)
 plane(n,P)
 assert len(set().union(*map(set,U)))==2*len(U)
 return dict(n=n,P=P,U=U,bad=child['bad'],parent=z,tile=child,maps=maps)
def save(z,path):
 b=z['bad'];k=len(z['U']);bits=tuple([1-b]+[b]*(k-1));c=lift(z,bits)
 D=dict(n=z['n'],edges_part1=sorted(z['P'][0]),edges_part2=sorted(z['P'][1]),ports=z['U'],forbidden=[b]*k,colouring9=c)
 path.write_text(json.dumps(D))
def main():
 p=argparse.ArgumentParser();p.add_argument('--emit',type=Path);p.add_argument('--depth',type=int,default=3);a=p.parse_args()
 z=json.loads((HERE/'inputs.json').read_text());p0=root(z['positive_unit']);n0=root(z['negative_unit'])
 if a.emit:a.emit.mkdir(exist_ok=True,parents=True)
 for key in ('donor_root','bank_root'):
  v=root(z[key])
  for j in range(1,a.depth+1):
   v=grow(v,p0 if v['bad']==1 else n0)
   k=len(v['U']);n=v['n'];b=v['bad']
   test=[tuple(int(i==f) ^ b for f in range(k))for i in range(k)]+[(1-b,)*k,tuple(f%2 for f in range(k))]
   for bits in test:
    c=lift(v,bits);colour_ok(n,v['P'],c);assert tuple(int(c[u]==c[w])for u,w in v['U'])==bits
   print(key,j,n,len(v['P'][0]|v['P'][1]),'flags',k,'forbidden constant',b)
   if a.emit:save(v,a.emit/f'{key}-{j}.json')
if __name__=='__main__':main()
