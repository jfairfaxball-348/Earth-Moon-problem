"""Check certified rank-nine donor, native fold, and genuinely joint comparison."""
import argparse,json
from itertools import combinations,product
from pathlib import Path
R=Path(__file__).resolve().parent
def load(path):return json.loads(path.read_text())
def E(rows):return set(map(tuple,rows))
def key(u,v):return tuple(sorted((u,v)))
def geometry(d):
 n=d['n'];edges=E(d['edges']);P=list(map(E,d['pages']))
 assert not P[0]&P[1] and P[0]|P[1]==edges
 for p,R in zip(P,d['rot'],strict=True):
  assert len(R)==n
  D={(a,b)for u,v in p for a,b in ((u,v),(v,u))}
  assert {(u,v)for u,L in enumerate(R)for v in L}==D
  assert all(len(L)==len(set(L))for L in R)
  V=set(range(n))
  while V:
   comp=[min(V)];V.remove(comp[0])
   for u in comp:
    for v in R[u]:
     if v in V:comp.append(v);V.remove(v)
   if len(comp)==1:continue
   Q={(a,b)for a in comp for b in R[a]};m=len(Q)//2;faces=0
   while Q:
    a,b=z=min(Q);faces+=1
    while (a,b)in Q:
     Q.remove((a,b));a,b=b,R[b][(R[b].index(a)+1)%len(R[b])]
    assert (a,b)==z
   assert len(comp)-m+faces==2
 N=[set()for _ in range(n)]
 for a,b in edges:N[a].add(b);N[b].add(a)
 def clique(V,k):
  while len(V)>=k:
   a=min(V);V.remove(a)
   if k==1 or clique(V&N[a],k-1):return True
  return False
 assert not clique(set(range(n)),8)
 proper(d['word9'],n,edges)
 return P

def proper(w,n,E):
 assert len(w)==n and all(isinstance(c,int) and 0<=c<9 for c in w)
 assert all(w[a]!=w[b]for a,b in E)


def nine_seed(U,n):
 missing=set(combinations(range(n),2))-U
 if n==9:assert not missing;return
 assert n==11
 X={u for e in missing for u in e};assert len(X)==len(missing)==5
 assert all(sum(u in e for e in missing)==2 for u in X)

def donor():
 d=load(R/'sparse134-donor.json');U=E(d['base_edges']);X=set(range(11));nine_seed(U,11)
 assert len(d['steps'])==2
 for q in d['steps']:
  T=E(q['local_edges']);m=dict(q['new_map']);a,b=q['local_gap'];e=tuple(q['old_edge'])
  n=q['local_order'];assert sorted(m)==list(range(n)) and len(set(m.values()))==n
  assert key(a,b)not in T and e in U;nine_seed(T|{key(a,b)},n)
  x,=X&set(m.values());assert x in e and x in (m[a],m[b])
  y,=set(e)-{x};z,={m[a],m[b]}-{x}
  assert key(y,z)==tuple(q['bridge'])
  U=(U-{e})|{key(m[i],m[j])for i,j in T}|{key(y,z)};X|=set(m.values())
 assert len(U)==134 and X==set(range(29)) and U==E(d['edges'])
 proper(d['word9'],29,U)
 return U

def run():
 U=donor();d=load(R/'source.json');P=geometry(d);G=P[0]|P[1]
 h=load(R/'fold-29-153.json');Q=geometry(h);H=Q[0]|Q[1]
 assert {e for e in G if e[1]<29}>=U and U<=H and len(H)==153
 assert h['identified']==[17,29] and (17,29)not in G
 def q(x):return 17 if x==29 else x
 I=[{key(q(u),q(v))for u,v in p}for p in P]
 assert I[0]|I[1]==H
 assert all(I[j]-I[1-j]<=Q[j]<=I[j]for j in range(2))
 w=h['strict_fold_word'];proper(w,30,G);assert w[17]==w[21] and (17,21)in H-G
 for g in sorted(R.glob('remount-*.json')):
  x=load(g);T=geometry(x);assert x['n']==30
  j,e=x['moved'];e=tuple(e);assert (j,e)==(1,(2,15))
  for t,page in enumerate(T):
   assert {f for f in page if f[1]<29}==(Q[t]-{e} if t==j else Q[t]|{e})
  E0=T[0]|T[1];Z={u for u,v in E0 if v==29};assert len(Z)==9
  w=x['blocked_word'];proper(w,29,H);assert len({w[u]for u in Z})==9
  print(g.name,len(E0),list(map(len,T)),sorted(Z))
 print('Verified both quotient owners, donor rank, all page rotations, and strict fold/remount cuts.')
if __name__=='__main__':run()
