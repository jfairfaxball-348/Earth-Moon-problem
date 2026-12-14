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
 n=d['n'];E=set(map(tuple,d['edges']));P=[set(map(tuple,p))for p in d['pages']];R=set(d['roots']);V=set(range(n))
 assert n==10 and R=={0,1,2} and len(E)==len(d['edges'])==41
 assert E==(K(set(range(9)))-{(0,3)})|join([9],range(3,9))
 assert len(P)==2 and P[0]|P[1]==E and not(P[0]&P[1])
 for F,Q in zip(P,d['rot']):rot(F,Q,n)
 for F in P:
  private=V-R
  while private:
   v=min(private);private.remove(v);C={v};J=[v]
   for x in J:
    for y in sorted(private):
     if e(x,y) in F:private.remove(y);C.add(y);J.append(y)
   assert sum(any(e(x,y) in F for y in C)for x in R)<=2
 k8=set(range(1,9));assert K(k8)<=E
 proper(E,n,d['word8'],8)
 proper(E,n,d['full_word9'],9)
 assert len(set(d['full_word9'][:9]))==9 and d['full_word9'][9] in {d['full_word9'][x]for x in R}
 if 'augmented_rot' in d:
  for F,Q in zip(P,d['augmented_rot']):rot(F|K(R),Q,n)
 print('native 10/41; exact eight; two quiet interiors; layers',list(map(len,P)),'root triangle glue certified','augmented_rot' in d)
if __name__=='__main__':
 for d in json.loads(Path(__file__).with_name('graph.json').read_text()):check(d)
