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
def has8(V,E):
 J={v:{b if a==v else a for a,b in E if v in (a,b)}for v in V}
 W={}
 def step(q):
  if len(W)==len(V):return True
  z={v:{W[u]for u in J[v]if u in W}for v in V if v not in W};v=max(z,key=lambda v:(len(z[v]),len(J[v]),-v))
  for c in range(min(8,q+1)):
   if c in z[v]:continue
   W[v]=c
   if step(max(q,c+1)):return True
   W.pop(v)
  return False
 return step(0)
def geom(d):
 n=d['n'];E=set(map(tuple,d['edges']));P=[set(map(tuple,p))for p in d['pages']]
 assert len(E)==len(d['edges']) and all(0<=u<v<n for u,v in E)
 assert len(P)==len(d['rot'])==2 and not(P[0]&P[1]) and P[0]|P[1]==E
 for a,b in zip(P,d['rot']):rot(a,b,n)
 proper(E,n,d['word9'],9)
 return E,P
def check(d):
 E,P=geom(d);n=d['n'];U=set(d['reader_sites']);assert n==21 and len(E)==95 and list(map(len,P))==[48,47]
 assert U==set(range(13))
 A=set(range(7));B={0,*range(7,13)}
 F=(K(A)-{(0,1)})|(K(B)-{(0,7)})|{(1,7)}
 assert set(map(tuple,d['reader']))==F
 G=set(d['guard_clique']);a,b=d['universals'];G0=G-{a,b};assert G==set(range(13,21))
 assert E==F|join(U,[a,b])|K(G)
 # Each arm with only six colours must identify the endpoints of its
 # one missing edge. If both do, site 0 would match both 1 and 7,
 # contrary to the actual edge 1--7. Thus at least one arm uses
 # seven, and the two universal guards exclude their distinct hues.
 for t,w in d['arm_modes']:
  proper(E,n,w,9)
  Q=[w[v]for v in (0,1,7)];M={}
  assert tuple(M.setdefault(c,len(M))for c in Q)==tuple(t)
  assert len({w[v]for v in A})==7 or len({w[v]for v in B})==7
  for S in [A,B]:
   if len({w[v]for v in S})==7:assert {w[v]for v in G0}<={w[v]for v in S}
 assert {tuple(t)for t,w in d['arm_modes']}=={(0,0,1),(0,1,0),(0,1,2)}
 B0=d['source'];F0,Q=geom(B0);assert (B0['n'],len(F0))==(15,68)
 assert F0==F|join(U,[a,b])|{e(a,b)}
 assert e(a,b) in Q[0] and e(a,b) not in Q[1]
 rot(Q[1]|{e(a,b)},B0['back_guard_rotation'],15)
 print('native sparse rank-nine frame, six hues in at least one of two arms; all three arm modes')
if __name__=='__main__':check(json.loads(Path(__file__).with_name('graph.json').read_text()))
