"""Verify the complete matching and one-sheet ordinary nine-colour controls."""
import json,itertools as I
from pathlib import Path
from rotation_replay import verify_pages
D=Path(__file__).parent
def edge(a,b):return tuple(sorted((a,b)))
def clique(A):return {edge(a,b)for a,b in I.combinations(A,2)}
def cycle(v):return {edge(a,b)for a,b in zip(v,v[1:]+v[:1])}
def canon(w):
 x={}
 return tuple(x.setdefault(c,len(x))for c in w)
def check(d):
 F=verify_pages(d);w=d['word9']
 assert len(w)==d['n'] and set(w)<=set(range(9)) and all(w[u]!=w[v]for u,v in F)
 return F
def binary(d):
 F=check(d);n=d['n'];p=d['probe'];M=clique(range(n))-F
 assert (n,len(F),p)==(12,59,0)
 assert M==cycle(d['complement_cycle'])|{edge(p,u)for u in d['mates']}
 assert not any(clique(A)<=M for A in I.combinations(range(n),3))
 Q=[x for x in I.combinations(sorted(M),3)if len(set().union(*map(set,x)))==6]
 assert Q and all(any(p in e for e in X)for X in Q)
 assert {next(next(v for v in e if v!=p)for e in X if p in e)for X in Q}==set(d['mates'])
 assert not any(len(set().union(*map(set,x)))==8 for x in I.combinations(sorted(M),4))
 print('12/59 exact nine; probe always takes one of its two actual mate colours')
def quiet(d,first):
 F=check(d);p=d['probe'];K=d['body_clique'];R=d['body_rim'];U=set(range(12));H=U-{p}
 G=F&clique(H)
 assert len(F)==(56 if first else 58) and len(G)==50
 assert clique(K)|{edge(a,b)for a,b in I.product(K,R)}<=G
 B=G&clique(R);assert len(B)==5 and all(sum(i in e for e in B)==2 for i in R)
 graphs=[{tuple(e)for e in q}for q in d['pages']]
 S={u for u in H if edge(u,p)in F}
 if first:
  assert not any(p in e for e in graphs[d['owner']^1])
 assert len(S&set(K))==(4 if first else 5)
 steps=[];W=set()
 for wr in I.product(range(6,9),repeat=5):
  if canon(wr)!=tuple(x-6 for x in wr):continue
  w=dict(zip(sorted(K),range(6)));w.update(zip(R,wr))
  if any(w[u]==w[v]for u,v in B):continue
  U0=set(range(9))-{w[x]for x in S};assert U0;W.add(wr)
  missing={w[x]for x in set(K)-S};assert U0&set(range(6))==missing
  steps.append(len(U0))
 assert len(W)==5
 assert sorted(steps)==([3]*5 if first else ([1,1,1,2,2] if d['extra']==[4,8] else [1,2,2,2,2]))
 print(len(F),'edges; old normalized modes have allowed root palette sizes',sorted(steps))
if __name__=='__main__':
 z=json.loads((D/'charts.json').read_text());binary(z['binary'])
 for i,d in enumerate(z['quiet']):quiet(d,i==0)
