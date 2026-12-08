import itertools as it,json
from pathlib import Path
def e(u,v):return tuple(sorted((u,v)))
def es(P):return set(map(tuple,P))
def K(V):return set(it.combinations(sorted(V),2))
def X(A,B):return {e(u,v)for u,v in it.product(A,B)}
def planar(n,P,R):
 T={(a,b)for a,S in enumerate(R)for b in S};assert len(R)==n and len(T)==2*len(P) and {e(a,b)for a,b in T}==P
 assert all(len(S)==len(set(S))and a not in S for a,S in enumerate(R))and all((b,a)in T for a,b in T)
 f=sum(not S for S in R)
 while T:
  a,b=t=min(T);f+=1
  while (a,b)in T:
   T.remove((a,b));S=R[b];a,b=b,S[(S.index(a)+1)%len(S)]
  assert (a,b)==t
 V=set(range(n));c=0
 while V:
  c+=1;L=[V.pop()]
  for u in L:
   for v in V&set(R[u]):V.remove(v);L.append(v)
 assert n-len(P)+f==2*c
def word(C,n,E,k):
 assert len(C)==n and all(0<=t<k for t in C) and all(C[u]!=C[v]for u,v in E)


def count(q,E):
 D=set(range(17));R=q['roots'];ind=E&K(D)
 assert ind==es(q['kept_donor']) and all(K(T)&ind for T in it.combinations(D,3))
 m={u:{v for v in D-{u}if e(u,v)not in ind}for u in D}
 def matching(X):
  if not X:yield [];return
  u=min(X)
  for v in sorted(m[u]&X):
   for M in matching(X-{u,v}):yield [(u,v)]+M
 A={u:{v for v in R if e(u,v)in E}for u in R}
 def proper(U,L):
  if not U:return True
  v=min(U,key=lambda u:(L[u].bit_count(),u))
  if not L[v]:return False
  W=U-{v};C=L[v]
  while C:
   k=C&-C;C-=k
   if proper(W,{u:L[u]&(~k if u in A[v]else 511)for u in W}):return True
  return False
 ans=[0]*17;n=0
 for s in sorted(D):
  for P in matching(D-{s}):
   Q=[(s,)]+P;n+=1
   L={u:sum(1<<i for i,t in enumerate(Q)if all(e(u,v) not in E for v in t))for u in R}
   ans[s]+=proper(set(R),L)
 return n,ans

if __name__=='__main__':
 q=json.loads(Path(__file__).with_name('shared-edge-fan.json').read_text())
 P=list(map(es,[q['edges_part1'],q['edges_part2']]))
 E=es(q['edges']);assert (q['n'],len(E))==(23,126) and not P[0]&P[1] and E==P[0]|P[1]
 assert list(map(len,P))==[63,63]
 A,B=map(set,q['root_groups']);R=set(q['roots'])
 assert len(A)==len(B)==4 and A&B==set(q['shared_root_edge']) and A|B==R
 assert K(A)|K(B)<=E and K(R)<=E and min(sum(v in f for f in E)for v in R)>=9
 for j,X in enumerate(q['rotations']):planar(23,P[j],X)
 word(q['nine'],23,E,9)
 n,p=count(q,E)
 assert n==35616 and p==q['matching_by_singleton'] and sum(p)==q['matching_survivors']
 print('6 real roots, clique seam',q['shared_root_edge'],'root degrees',[sum(v in f for f in E)for v in q['roots']])
 print('Surviving donor patterns',sum(p),'of',n,p)
