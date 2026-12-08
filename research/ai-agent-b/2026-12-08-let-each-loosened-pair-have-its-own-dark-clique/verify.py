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

def J(A,B):return {e(u,v)for u,v in it.product(A,B)}
def word(w,n,F,k):assert len(w)==n and set(w)<=set(range(k)) and all(w[u]!=w[v]for u,v in F)
def al(G,L):
 return max(k for k in range(len(G)+1)if any(not K(S)&L for S in it.combinations(range(len(G)),k)))
home=Path(__file__).resolve().parent
for i,m,t,native,sheets in [(1,193,1,178,[89,89]),(2,196,1,185,[96,89]),(3,205,2,187,[93,94])]:
 z=json.loads((home/f'visibility-{i}.json').read_text());n=z['n'];F=es(z['target']);P=[es(z['edges_part1']),es(z['edges_part2'])];N=P[0]|P[1]
 assert n==37 and len(F)==m and len(N)==native and N==es(z['edges'])and not P[0]&P[1]and N<=F
 if sheets is not None:assert list(map(len,P))==sheets
 GG=z['groups'];X,Y=GG[0];B=[X,Y]+[x[0]for x in GG[1:]]
 W=set(z['moved_seam']);L=set(Y)|W;U=z['donor'];K0=es(z['donor_body']);F0=es(z['frame'])
 assert len(set(U))==17 and len(sum(B,[]))==20 and sorted(sum(B,[])+U)==list(range(n))
 assert K0<=K(U) and K0|F0<=F and all(K(A)&K0 for A in it.combinations(U,3))
 A=[X+Y]+B[2:]
 expected=set.union(*(K(v)for v in B))|set.union(*(J(A[j],A[(j+1)%5])for j in range(5)))
 assert F0==expected-J(X,W)
 # Roles have alpha two once all nominal seams are present, and at
 # most three occupants after relaxing X--Y and X--W.
 nominal=expected|J(X,Y)
 mnom={(j,j0)for j,j0 in it.combinations(range(6),2)if J(B[j],B[j0])<=nominal}
 hard={(j,j0)for j,j0 in it.combinations(range(6),2)if J(B[j],B[j0])<=F0}
 assert al(B,mnom)==2 and al(B,hard)<=3
 Z=set()
 for x,v in it.product(X,L):
  if e(x,v)in F:continue
  S0=frozenset(d for d in U if e(x,d)not in F and e(v,d)not in F)
  assert K(S0)<=K0;Z.add(S0)
 assert len(Z)==t and not any(J([u],L)<=F for u in U)
 word(z['frame_nine'],n,F0,9);word(z['colouring10'],n,F,10);word(z['nine'],n,N,9)
 for W0,R in zip(P,z['rotations'],strict=True):planar(n,W0,R)
 print('37/'+str(m),'exact ten,',t,'distinct residual clique(s), no universal secondary; native',native,list(map(len,P)))

# Independently check the inherited geometry obstruction on each literal target.
from itertools import combinations as _choose
import json as _json
from pathlib import Path as _Path
for _i,_I in enumerate([range(1,20), [0,*range(2,20)], range(1,20)],1):
    _q=_json.loads((_Path(__file__).parent/f"visibility-{_i}.json").read_text())
    _H={tuple(sorted(_ab)) for _ab in _q["target"]}
    assert len(set(_I))==19
    assert all(any(_ab in _H for _ab in _choose(sorted(_abc),2)) for _abc in _choose(_I,3))
print("All three full targets contain the labelled independence-two obstruction.")
