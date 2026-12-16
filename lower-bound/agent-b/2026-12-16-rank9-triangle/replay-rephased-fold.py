"""Verify native rephasing, literal ablation words, and exact donor projection counts."""
from itertools import combinations
import json,sys
from pathlib import Path
R=Path(__file__).resolve().parent
def read(fn):return json.loads(fn.read_text())
def edge(S):
 F={tuple(e)for e in S}
 assert len(F)==len(S) and all(u<v for u,v in F)
 return F
def proper(w,n,F):
 assert len(w)==n and all(isinstance(c,int) and 0<=c<9 for c in w)
 assert all(w[u]!=w[v]for u,v in F)
def planar(n,P,J):
 assert len(J)==n and all(len(set(F))==len(F)for F in J)
 Q={(u,v)for u,F in enumerate(J)for v in F}
 assert Q=={(u,v)for a,b in P for u,v in ((a,b),(b,a))}
 todo=set(range(n))
 while todo:
  start=min(todo);todo.remove(start);C=[start]
  for u in C:
   for v in J[u]:
    if v in todo:todo.remove(v);C.append(v)
  if len(C)==1:continue
  D={(u,v)for u in C for v in J[u]};m=len(D)//2;f=0
  while D:
   u,v=seed=min(D);f+=1
   while (u,v)in D:
    D.remove((u,v));u,v=v,J[v][(J[v].index(u)+1)%len(J[v])]
   assert (u,v)==seed
  assert len(C)-m+f==2
def kfree(n,E,k):
 N=[set()for i in range(n)]
 for u,v in E:N[u].add(v);N[v].add(u)
 def contains(S,j):
  while len(S)>=j:
   u=min(S);S.remove(u)
   if j==1 or contains(S&N[u],j-1):return True
  return False
 return not contains(set(range(n)),k)
def geometry(G,D):
 n=G['n'];F=edge(G['edges'])
 assert all(0<=u<v<n for u,v in F) and edge(D['edges'])<=F
 assert G['status']=='CONTROL'
 assert len(G['pages'])==len(G['rot'])==2
 A=[edge(p)for p in G['pages']]
 assert A[0].isdisjoint(A[1]) and A[0]|A[1]==F
 for p,j in zip(A,G['rot']):planar(n,p,j)
 proper(G['word9'],n,F);assert kfree(n,F,8)
 return F,A

def replay(G,B,D):
 n=G['n'];F,A=geometry(G,D);E=edge(B['edges']);S=[edge(p)for p in B['pages']]
 assert E<=F and n==B['n']
 assert edge(G['added'])==F-E and edge(G['transfers'])==((A[0]^S[0])&E)
 W={tuple(e):w for e,w in G['ablations']}
 assert W.keys()==F-E
 for (u,v),w in W.items():
  proper(w,n,F-{(u,v)});assert w[u]==w[v]
 print(n,len(F),list(map(len,A)),len(G['transfers']),sorted(F-E))

if __name__=='__main__':
 B=read(R/'wide-fold-30-160.json')
 D=read(R.parent/'2026-12-15-sparse-dual-receivers'/'sparse134-donor.json')
 for arg in sys.argv[1:] or ['rephased-fold-161.json','rephased-fold-164.json']:
  G=read(Path(arg));replay(G,B,D)
 if not sys.argv[1:]:
  Z=read(R/'rephased-fold-164.json')
  U={e for e in edge(Z['edges'])if e[1]<29}
  add={(4,17),(17,21),(17,22),(17,26),(17,27)}
  X=read(R/'combined-fold-156.json')
  Y=read(R/'combined-remount-165.json')
  H,P=geometry(X,D)
  assert X['n']==29 and H==U|add and U.isdisjoint(add)
  H2,P2=geometry(dict(X,pages=X['alternate_pages'],rot=X['alternate_rot']),D)
  assert H2==H and P!=P2
  M,Q=geometry(Y,D)
  S={u for u,v in M-H if v==29}
  assert Y['n']==30 and H<=M and M-H=={(u,29)for u in S}
  assert sorted(S)==Y['novel_contacts'] and len(S)==9
  w=Y['example_blocked'];proper(w,29,H);assert len({w[u]for u in S})==9
  print('Combined 29/156:',list(map(len,P)),list(map(len,P2)),
        '; remounted 30/165:',list(map(len,Q)),sorted(S))
