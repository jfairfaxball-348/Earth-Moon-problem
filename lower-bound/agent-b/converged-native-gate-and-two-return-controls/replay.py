from pathlib import Path
import json,itertools as I,base64,zlib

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
def canon(word):
 c={}
 return tuple(c.setdefault(x,len(c)) for x in word)
def sector(d,E,O,A,B,w,C):
 g=d["forced_reader"];c=d["forced_hue"]
 L=[{w[u] for u in O if e(u,v)in E}for v in A];F=L[next(i for i,v in enumerate(A)if v!=g)]
 assert len(F)==3 and c in F
 for v,M in zip(A,L):
  assert (F-M)==({c}if v==g else set())
 assert {u for u in A for v in B if e(u,v)in E}=={g}
 W=w+[0]*(g-len(O))+[c]
 J=[{W[u]for u in O+[g]if e(u,v)in E}for v in B]
 assert sorted(set.intersection(*J))==C and len(C)>=3
 # A first extension must assign c at g, else seven colours fit in six.
 # The indicated common forbidden hues then block all second extensions.

def thin(d):
 d['blocked_cases']=json.loads(zlib.decompress(base64.b85decode(d['blocked_cases_b85'])))
 n=d['n'];E=set(map(tuple,d['edges']));P=[set(map(tuple,p))for p in d['pages']]
 assert len(E)==len(d['edges']) and all(0<=u<v<n for u,v in E)
 assert n==51 and not(P[0]&P[1]) and P[0]|P[1]==E
 for p,R in zip(P,d['rot']):rot(p,R,n)
 O=d['old_labels'];A=d['first_readers'];B=d['second_readers'];g=d['forced_reader'];c=d['forced_hue']
 assert O+A+B==list(range(n))
 reader(E,A);reader(E,B)
 Z={tuple(e)for e in d['rank_floor']};R=sorted({u for e in Z for u in e})
 assert Z<=E and len(Z)==69 and len(R)==15 and not has8(R,Z)
 proper(E,n,d['word9'],9)
 assert {(u,v)for u in A for v in B if e(u,v)in E}=={(g,next(v for v in B if e(g,v)in E))}
 H={e for e in E if e[1]<len(O)}
 bas=set(map(tuple,d['original_edges']));assert bas<=E and len(bas)==221
 M=d['old_support'];assert M==sorted({u for u in O for v in A+B if e(u,v)in bas})
 C0=set()
 for p,C in d['blocked_cases']:
  proper(H,len(O),p,9)
  sector(d,E,O,A,B,p,C)
  C0.add(canon(p[u]for u in M))
 assert len(C0)==len(d['blocked_cases']) and len(C0)==356
 p,Z=d['quiet_detector_receipt']
 assert any(q==p for q,_ in d['blocked_cases']) and p==Z[:len(O)] and Z[g]!=c
 proper({e for e in E if not(set(e)&(set(A)-{g}))},n,Z,9)
 print('one actual transmission edge; distinct blocked old projections:',len(C0))
if __name__=='__main__':
 z=json.loads(Path(__file__).with_name('graph.json').read_text());thin(z['single_link_sector']);check(z['compact_fork'])
 f=z['exclusive_fork'];assert e(*f['trigger_two']) in set(map(tuple,f['edges']));check(f)
