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
def reader(E,R):
 A=R[:4];B=R[4:]
 assert len(A)==4 and len(B)==5 and len(set(R))==9
 assert {e for e in E if set(e)<=set(R)}==K(A)|join(A,B)|{e(a,b)for a,b in zip(B,B[1:]+B[:1])}
def neighbourhood(E,V,R,w):
 return [{w[u]for u in V if e(u,v)in E}for v in R]
def check(d):
 n=d['n'];E=set(map(tuple,d['edges']));P=[set(map(tuple,p))for p in d['pages']]
 assert len(E)==len(d['edges']) and all(0<=a<b<n for a,b in E)
 assert len(P)==len(d['rot'])==2 and not(P[0]&P[1]) and P[0]|P[1]==E
 for p,r in zip(P,d['rot']):rot(p,r,n)
 O=d['old_labels'];A=d['first_readers'];B=d['second_readers'];C=d['third_readers'];m=len(O)
 assert O+A+B+C==list(range(n))
 for a in (A,B,C):reader(E,a)
 V={tuple(e)for e in d['rank_floor']};T=sorted({u for a in V for u in a})
 assert V<=E and set(T)<=set(O) and len(V)==69 and len(T)==15 and not has8(T,V)
 proper(E,n,d['word9'],9)
 x,y=d['trigger_two'];h=d['forced_hue'];w=d['old_fixed']
 assert x!=y and {x,y}<=set(A)
 f=d['old_chart_word'];assert f[y]==h and f[:m]==w
 L=neighbourhood(E,O,A,w);F=L[next(i for i,v in enumerate(A)if v not in (x,y))]
 assert len(F)==3 and h in F
 for i,v in enumerate(A):
  assert F-L[i]==({h}if v in (x,y)else set())
 # If neither gate uses h, every first-reader vertex avoids all of F.
 for R,g in ((B,x),(C,y)):
  A0={u for u in range(n)if u not in O+R and any(e(u,v)in E for v in R)}
  assert A0=={g}
  G=neighbourhood(E,O+[g],R,w+[0]*(g-m)+[h])
  assert len(set.intersection(*G))>=3
  # Taking h at that gate leaves its detector with at most six hues.
 for R,word,p,q in ((B,d['without_second_word'],x,y),(C,d['without_third_word'],y,x)):
  proper({e for e in E if not(set(e)&set(R))},n,word,9)
  assert word[:m]==w and word[p]==h and word[q]!=h
 print('checked joint two-gate obstruction:',n,len(E),list(map(len,P)),x,y,h)
if __name__=='__main__':
 d=json.loads(Path(__file__).with_name('graph.json').read_text())
 check(d)
 E=set(map(tuple,d['edges']));P=[set(map(tuple,p))for p in d['pages']]
 x,y=d['trigger_two'];h,u,v=d['detached_signal'];A=d['first_readers'];B=d['third_readers']
 assert (d['n'],len(E),list(map(len,P)))==(62,268,[138,130])
 assert e(x,y) in E and u==y and v in B and h in (0,1)
 assert {e(i,j) for i in A for j in B if e(i,j) in E}=={e(u,v)}
 assert e(u,v)in P[h] and not any(v in a and set(a)<=set(B) for a in P[h])
 print("adjacent two-gate exclusive choice, with one physical cross edge into the detached third-reader site")
