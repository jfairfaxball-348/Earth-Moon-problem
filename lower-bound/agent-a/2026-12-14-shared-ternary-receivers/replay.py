"""Replay two separate rank-eight panels on the same old donor."""
from pathlib import Path
from itertools import combinations
from collections import Counter
import json,sys

def e(a,b):return tuple(sorted((a,b)))

def K(S):return set(combinations(sorted(S),2))

def joined(A,B):return {e(a,b)for a in A for b in B}

def plain(n,E,w):
 assert len(w)==n and set(w)==set(range(9))
 assert all(w[u]!=w[v]for u,v in E)

def rotation(n,P,R):
 assert len(R)==n and all(len(a)==len(set(a))for a in R)
 D={(u,v)for u,N in enumerate(R)for v in N};assert D=={(u,v)for a,b in P for u,v in ((a,b),(b,a))}
 S=set(range(n))
 while S:
  H={min(S)};Q=list(H)
  for k in Q:
   for v in R[k]:
    if v not in H:H.add(v);Q.append(v)
  S-=H
  if len(H)==1:continue
  W={(u,v)for u in H for v in R[u]};m=len(W)//2;f=0
  while W:
   x,y=st=min(W);f+=1
   while (x,y)in W:
    W.remove((x,y));x,y=y,R[y][(R[y].index(x)-1)%len(R[y])]
   assert (x,y)==st
  assert len(H)-m+f==2

def words(V,E,k,K0):
 I={v:i for i,v in enumerate(V)};n=len(V);nei=[[]for _ in V]
 for u,v in E:nei[I[u]].append(I[v]);nei[I[v]].append(I[u])
 yes=(1<<k)-1;allow=[yes]*n;w=[-1]*n;assigned=0
 assert len(K0)<=k and K(K0)<=E
 for c,v in enumerate(K0):
  i=I[v];w[i]=c;assigned|=1<<i
  for j in nei[i]:allow[j]&=~(1<<c)
 def dfs(S):
  U=((1<<n)-1)^S
  if not U:yield tuple(w);return
  i=min((j for j in range(n)if U>>j&1),key=lambda j:(allow[j].bit_count(),-len(nei[j])))
  A=allow[i]
  while A:
   b=A&-A;A-=b;w[i]=b.bit_length()-1
   L=[j for j in nei[i]if not(S>>j&1) and allow[j]&b]
   for j in L:allow[j]^=b
   yield from dfs(S|(1<<i))
   for j in L:allow[j]^=b
  w[i]=-1
 yield from dfs(assigned)

def verify(d,count=False):
 n=d['n'];n0=d['nold'];F=set(map(tuple,d['old_edges']));E=set(map(tuple,d['edges']));P=[set(map(tuple,v))for v in d['pages']]
 assert len(E)==len(d['edges']) and P[0]|P[1]==E and not P[0]&P[1]
 assert all(0<=a<b<n for a,b in E)
 for p,r in zip(P,d['rot']):rotation(n,p,r)
 assert F=={(a,b)for a,b in E if b<n0} and n0==21 and len(F)==101
 plain(n,E,d['word9'])
 original=d['old_panel'];assert original['roots']==n0
 H=F.copy();pieces=[]
 for i,(g,A) in enumerate(zip(d['guards'],d['portsets'])):
  V=set(range(n0+10*i,n0+10*(i+1)))
  D={v:{u for u in range(n0) if e(u,v)in E}for v in V}
  assert all(g in N and len(N)==2 for N in D.values())
  lifts={v:next(iter(N-{g})) for v,N in D.items()}
  assert set(lifts.values())==set(A) and all(e(g,u) in F for u in A)
  C={v+10*i for v in original['panel_cycle']};U={v+10*i for v in original['panel_clique']};assert C|U==V and len(C)==len(U)==5
  cycle={z for z in E if set(z)<=C}
  assert len(cycle)==5 and all(sum(v in z for z in cycle)==2 for v in C)
  R=cycle|K(U)|joined(C,U)
  J=R|{e(u,v)for v,W in D.items()for u in W}
  H|=J;pieces.append((V,R,D,g,A,J))
 assert H==E and len(pieces)==2 and len(E)==221 and n==41
 S=set(d['open_terminals']);assert S=={u for *_,g,A,J in pieces for u in [g,*A]}
 for a,b in combinations(sorted(S),2):
  if e(a,b)in E:continue
  Q={v for v in range(n)if v not in (a,b)and e(a,v)in E and e(b,v)in E}
  assert all(not K(T)<=E for T in combinations(sorted(Q),7))
 for i,w in enumerate(d['old_words']):
  assert len(w)==n0 and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in F)
  V,R,D,g,A,J=pieces[i]
  assert len({w[a]for a in A})==1 and w[g]!=w[A[0]]
  sep=d['separate_extensions'][i];assert sep[:n0]==w
  plain(n,F|pieces[1-i][-1],sep)
 pin=(0,1,2,4,6,7,8,9);assert next(words(list(range(n0)),F,8,pin),None)is None
 if count:
  def oracle(piece,w):
   V,R,D,g,A,J=piece
   def dfs(L):
    if not L:return True
    v=min(L,key=lambda v:len(L[v]))
    return any(dfs({u:Q-{c}if e(u,v)in R else Q for u,Q in L.items()if u!=v})for c in L[v])
   return dfs({v:set(range(9))-{w[u]for u in W}for v,W in D.items()})
  memo=[{},{}];ct=Counter()
  for w in words(list(range(21)),F,9,pin):
   T=[]
   for i,p in enumerate(pieces):
    D0={};key=tuple(D0.setdefault(w[v],len(D0))for v in [p[-3],*p[-2]])
    if key not in memo[i]:memo[i][key]=oracle(p,w)
    T.append(memo[i][key])
   ct[tuple(T)]+=1
  assert sum(ct.values())==882000
  print('extend first / extend second:',dict(ct))
 print('verified exact-nine, quiet designated terminals, two complementary panels',n,len(E),list(map(len,P)))

def portfolio(d):
 n=d['n'];n0=d['body_n'];assert n0==21
 E=set(map(tuple,d['edges']));F=set(map(tuple,d['body_edges']))
 assert n==831 and len(E)==len(d['edges'])==4961 and all(0<=u<v<n for u,v in E)
 assert F=={(a,b)for a,b in E if b<n0} and len(F)==101
 w=d['word10'];assert len(w)==n and set(w)==set(range(10)) and all(w[u]!=w[v]for u,v in E)
 P=[set(map(tuple,p))for p in d['pages']]
 assert not P[0]&P[1] and P[0]|P[1]|set(map(tuple,d['unplaced']))==E
 assert not set(map(tuple,d['unplaced']))&(P[0]|P[1])
 for p,R in zip(P,d['rotations']):rotation(n,p,R)
 H=F.copy();seen=set(range(n0));W=set();old_pin=(0,1,2,4,6,7,8,9)
 A=[2,4,5,6,7,8,9,10,11];B=list(range(12,21))
 quiet={tuple(sorted((3,a,b)))for a in A for b in B}
 assert next(words(list(range(n0)),F,8,old_pin),None)is None
 for D in d['panels']:
  g=D['guard'];T=tuple(D['ports']);assert g in (0,1) and T in quiet-W and all(e(g,t)in F for t in T)
  V=set(D['clique']);U=set(D['cycle']);R=V|U
  assert len(V)==len(U)==5 and len(R)==10 and not seen&R
  A0={q for q in E if set(q)<=U};assert len(A0)==5 and all(sum(v in q for q in A0)==2 for v in U)
  M=dict(D['taps']);assert len(D['taps'])==10 and set(M)==R and set(M.values())==set(T)
  H|=K(V)|joined(U,V)|A0|joined([g],R)|{e(v,u)for v,u in M.items()}
  seen|=R;W.add(T)
 assert H==E and seen==set(range(n)) and W==quiet
 assert {row['guard']for row in d['panels']}=={0,1}
 assert max(sum(v in z for z in E)for v in range(n))<n-1
 for a,b in {e(u,v)for q in W for u,v in combinations(q,2)}:
  assert e(a,b)not in E
  C={v for v in range(n)if v not in (a,b) and e(a,v)in E and e(b,v)in E}
  assert all(not K(X)<=E for X in combinations(sorted(C),7))
 triples=sorted(W);index={t:1<<i for i,t in enumerate(triples)};ct=Counter()
 for w in words(list(range(n0)),F,9,old_pin):
  C=[[]for _ in range(9)]
  for v,c in enumerate(w):C[c].append(v)
  mask=0
  for Z in C:
   for t in combinations(Z,3):mask|=index.get(t,0)
  assert mask
  ct[mask]+=1
 assert sum(ct.values())==882000 and len(ct)==196
 assert all(1<<j in ct for j in range(81))
 print('exact ten by quiet ternary portfolio; split incomplete:',n,len(E),'patterns',len(ct),'guarded panels',len(W))

if __name__=='__main__':
 for f in sys.argv[1:]:
  if f=='--count':continue
  d=json.loads(Path(f).read_text())
  if 'panels' in d:portfolio(d)
  else:verify(d,'--count'in sys.argv)
