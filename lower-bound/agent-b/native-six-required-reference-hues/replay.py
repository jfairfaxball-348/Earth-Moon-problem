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
def body():
 C=list(range(4));R=list(range(4,9))
 return K(C)|join(C,R)|{e(u,v)for u,v in zip(R,R[1:]+R[:1])}
def base(d,E):
 G=d['guard_clique'];a,b=d['universals'];V=set(range(9))
 assert len(set(G))==len(G) and {a,b}<=set(G)
 assert K(G)<=E and join(V,[a,b])<=E
 assert {t for t in E if set(t)<=V}==body()
 # Reader rank seven and both universal guard hues excluded.
 # If one reference were missing, only six colours remain:
 # (9 - len(G)) outside the real clique plus (len(G) - 3).
 return G,a,b
def ordinary(d):
 E,P=geom(d);G,a,b=base(d,E)
 assert set(G)==set(range(9,d['n']))
 assert all(any(d['word9'][v]==d['word9'][r]for v in range(9))for r in G if r not in (a,b))
 print('ordinary native',d['n'],len(E),len(G)-2,'required distinct reference hues')
def oldwords(E,G,a,b):
 G0=[x for x in G if x not in (a,b)]
 assert len(G0)==6
 C=list(range(4));R=list(range(4,9))
 patterns=[(0,1,0,1,2),(0,1,0,2,1),(0,1,2,0,1),(0,1,2,0,2),(0,1,2,1,2)]
 for core in I.permutations(range(7),4):
  for v in I.permutations(sorted(set(range(7))-set(core))):
   for p in patterns:
    w=[-1]*17;w[:4]=core;w[4:9]=[v[i]for i in p];w[a]=7;w[b]=8
    for i,u in enumerate(G0):w[u]=i
    if all(w[i]!=w[j]for i,j in E):yield w
def hold(d):
 E,P=geom(d);x,y=d['held'];n=d['n'];w=d['phase_word']
 assert (x,y)==(17,18) and n==19 and (x,y) in P[d['held_owner']]
 proper(E-{(x,y)},n,w,9);assert w[x]==w[y]
 V=set(range(17))
 A={t for t in E if set(t)<=V};assert A==set(map(tuple,d['old_retained']))
 G,a,b=base(d['old'],A)
 L=[{u for u in V if e(u,v)in E}for v in (x,y)]
 assert [sorted(q)for q in L]==d['native_masks']
 # These are the only two new vertices. For a fixed old word their
 # lists can be tested exactly, and symmetry fixes the eight
 # clique hues. The following enumeration covers all old words.
 counts=[0,0,0]
 for s in oldwords(A,G,a,b):
  C,D=[set(range(9))-{s[u]for u in q}for q in L]
  counts[0]+=1
  if not C or not D:continue
  counts[1]+=1
  if len(C|D)>1:counts[2]+=1
 assert counts==[d['fixed_base_words'],d['open_word_count'],d['closed_extendible_old_words']]
 assert counts[0]==counts[1] and counts[2]<counts[1]
 print('actual held edge; old normalised words before and after',counts)
if __name__=='__main__':
 D=json.loads(Path(__file__).with_name('graph.json').read_text())
 for d in D['ordinary']:ordinary(d)
 hold(D['held'])
