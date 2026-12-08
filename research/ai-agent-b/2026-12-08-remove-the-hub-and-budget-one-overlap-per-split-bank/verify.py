import itertools as it,json
from pathlib import Path
def e(a,b):return tuple(sorted((a,b)))
def es(U):return set(map(tuple,U))
def K(V):return set(it.combinations(sorted(V),2))
def planar(n,P,R):
 T={(a,b)for a,S in enumerate(R)for b in S};assert len(T)==2*len(P) and {e(*f)for f in T}==P
 assert len(R)==n and all(len(S)==len(set(S))and all(a in R[b]for b in S)for a,S in enumerate(R))
 z=sum(not S for S in R)
 while T:
  a,b=s=min(T)
  while (a,b)in T:
   T.remove((a,b));S=R[b];a,b=b,S[(S.index(a)+1)%len(S)]
  assert (a,b)==s;z+=1
 c=0;V=set(range(n))
 while V:
  A=[V.pop()];c+=1
  for u in A:
   for v in set(R[u])&V:V.remove(v);A.append(v)
 assert n-len(P)+z==2*c

def join(A,B):return {e(u,v)for u,v in it.product(A,B)}
def clique(V,E,k):
 a={u:sum(1<<v for v in V if e(u,v)in E)for u in V}
 def test(S,k):
  while S.bit_count()>=k:
   u=S&-S;S-=u
   if k==1 or test(S&a[u.bit_length()-1],k-1):return True
  return False
 return test(sum(1<<u for u in V),k)
home=Path(__file__).resolve().parent
for n,m,m0,pages in [(49,273,236,[119,117]),(47,270,230,[114,116])]:
 z=json.loads((home/f'target-{n}.json').read_text());g=z['construction'];B=g['banks'];V=set(range(n));k=g['ring_length'];assert z['n']==n and len(B)==k==5
 A=[sum(W,[])for W in B];W=set(sum(A,[]))
 assert sum(map(len,A))==len(W) and g['physical_bank_sizes']==list(map(len,A))
 F=set().union(*(K(G0)for B0 in B for G0 in B0));F|=set().union(*(join(X,A[(j+1)%k])for j,X in enumerate(A)))
 assert F==es(g['frame']);replay=F.copy();covered=set()
 for d in g['donors']:
  i=d['bank'];assert i not in covered;covered.add(i);G=d['vertices'];Q=es(d['body_edges']);Y=set(d['whole_group1']);A0,B0=B[i]
  assert d['rank']==8 and len(set(G))==len(G)==15 and Q<=K(G) and all(K(U)&Q for U in it.combinations(G,3))
  assert sorted(set(G)&W)==d['old_seats'] and set(G)&set(A0+B0)==set()
  replay|=Q
  for u in G:replay|=join([u],B0 if u in Y else A0)
  assert all(join([u],A0)<=replay or join([u],B0)<=replay for u in G)
 assert {i for i,T in enumerate(B)if len(T)==2}==covered
 assert g['bank_demands']==[len(L)-int(i in covered)for i,L in enumerate(A)]
 assert sum(g['bank_demands'])>9*(k//2)
 assert replay==es(z['target'])and len(replay)==m and not clique(V,replay,9)and clique(V,K(V)-replay,4)
 P=[es(z['edges_part1']),es(z['edges_part2'])];F0=P[0]|P[1];assert not P[0]&P[1] and F0==es(z['edges']) and F0<=replay and len(F0)==m0 and list(map(len,P))==pages
 for X,R in zip(P,z['rotations'],strict=True):planar(n,X,R)
 for w,F,c in ((z['colouring10'],replay,10),(z['nine'],F0,9)):
  assert len(w)==n and set(w)<=set(range(c))and all(w[u]!=w[v]for u,v in F)
 print(n,m,'exact ten; no hub; demands',g['bank_demands'],'native',m0,pages)
