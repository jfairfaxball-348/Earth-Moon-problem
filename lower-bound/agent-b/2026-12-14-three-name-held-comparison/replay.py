from pathlib import Path
import json,itertools as I

def e(a,b):return tuple(sorted((a,b)))
def K(V):return set(I.combinations(sorted(V),2))
def join(A,B):return {e(a,b)for a,b in I.product(A,B)}
def proper(E,n,w,k):
 assert len(w)==n and all(0<=a<k for a in w)
 assert all(w[u]!=w[v]for u,v in E)
def rot(P,R,n):
 assert len(R)==n and all(len(x)==len(set(x))for x in R)
 T={(u,v)for u,N in enumerate(R)for v in N}
 assert T=={(a,b)for u,v in P for a,b in ((u,v),(v,u))}
 C=set(range(n));U=set(T)
 while C:
  j=min(C);S={j};C.remove(j);Q=[j]
  for v in Q:
   for u in R[v]:
    if u in C:C.remove(u);S.add(u);Q.append(u)
  if len(S)==1:continue
  F=0;E0=sum(len(R[v])for v in S)//2
  for v in S:
   for u in R[v]:
    if (v,u) not in U:continue
    F+=1;t=(v,u);i,j=t
    while (i,j) in U:
     U.remove((i,j));i,j=j,R[j][(R[j].index(i)-1)%len(R[j])]
    assert (i,j)==t
  assert len(S)-E0+F==2
 assert not U


def check(d):
 E=set(map(tuple,d['edges']));n=d['n'];V=set(range(n));P=[set(map(tuple,p))for p in d['pages']]
 assert n==17 and len(E)==len(d['edges'])==80 and list(map(len,P))==[37,43]
 assert not P[0]&P[1] and P[0]|P[1]==E
 for p,r in zip(P,d['rot']):rot(p,r,n)
 A=set(range(9));B={0,1,2,*range(9,15)}
 F=(K(A)-{(0,3)})|(K(B)-{(0,9)})|join([15],A-{0,1,2})|join([16],B-{0,1,2})|{(15,16)}
 assert F==E and K(set(range(1,9)))<=E
 proper(E,n,d['canonical_word8'],8)
 w=d['canonical_word8'].copy();w[16]=w[15]
 proper(E-{(15,16)},n,w,8)
 print('native exact-eight 17/80, real 15--16 comparison; equal endpoints on deletion')
if __name__=='__main__':check(json.loads(Path(__file__).with_name('graph.json').read_text()))
