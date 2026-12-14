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
 from collections import Counter
 n=d['n'];F=set(map(tuple,d['edges']));Q=[set(map(tuple,p))for p in d['pages']]
 assert n==16 and len(F)==len(d['edges'])==80 and list(map(len,Q))==[40,40]
 assert not Q[0]&Q[1] and Q[0]|Q[1]==F
 for P,R in zip(Q,d['rot']):rot(P,R,n)
 O=set(range(13));G={13,14};N=set(d['support']);U=set(map(tuple,d['source']['complement']))
 assert len(N)==7 and N<=O and len(U)==32
 assert all(not K(T)<=U for T in I.combinations(sorted(O),3))
 assert all(K(T)&U for T in I.combinations(sorted(O),6))
 assert F==(K(O)-U)|K(G)|join(O,G)|join([15],N)
 proper(F,n,d['word9'],9)
 # At most two old vertices share one colour, so every proper
 # 9-word uses six independent pairs and one singleton on O.
 def match(S):
  if not S:yield ();return
  a=min(S)
  for b in sorted(S-{a}):
   if e(a,b) in U:
    for word in match(S-{a,b}):yield ((a,b),*word)
 C=Counter()
 for v in O:
  for w in match(O-{v}):
   z=((v,),*w);C[sum(not (N&set(g))for g in z)]+=1
 assert sorted(C.items())==[(0,260),(1,756),(2,120)]
 print('native no-K8 exact-nine Ramsey aperture; old list counts',dict(sorted(C.items())))
if __name__=='__main__':check(json.loads(Path(__file__).with_name('graph.json').read_text()))
