"""Native independent palette watchers and strict extension witnesses."""
import itertools as I, json, gzip, base64, sys
def edge(a,b):return (a,b) if a<b else (b,a)
def pairs(A):return set(I.combinations(sorted(A),2))
def proper(E,w,n,k):
 assert len(w)==n and set(w)==set(range(k))
 assert all(w[a]!=w[b] for a,b in E)
def geom(d):
 n=d['n'];E=set(map(tuple,d['edges']));P=[set(map(tuple,p))for p in d['pages']]
 assert len(P)==2 and P[0]|P[1]==E and not P[0]&P[1]
 assert len(E)==len(d['edges']) and all(0<=a<b<n for a,b in E)
 for T,R in zip(P,d['rot']):
  assert len(R)==n and all(len(x)==len(set(x))for x in R)
  D={(u,v)for u,U in enumerate(R) for v in U};assert D=={p for a,b in T for p in ((a,b),(b,a))}
  S=set(range(n))
  while S:
   a=min(S);S.remove(a);V=[a]
   for u in V:
    for v in R[u]:
     if v in S:S.remove(v);V.append(v)
   P0={(u,v)for u,v in D if u in V};m=len(P0)//2;f=0
   if not P0:continue
   while P0:
    s=x=min(P0);f+=1
    while x in P0:
     P0.remove(x);u,v=x;x=(v,R[v][(R[v].index(u)-1)%len(R[v])])
    assert x==s
   assert len(V)-m+f==2
 return E,P

from pathlib import Path
def check(d,expected_n,expected_m,counts):
 n=d['n'];n0=d['n0'];F,P=geom(d)
 assert n==expected_n and n0==31 and len(F)==expected_m and list(map(len,P))==counts and len(d["history"])==n-n0
 assert all(pairs(T)&F for T in I.combinations(range(17),3))
 # The first 17 old labels contain no independent triple and need >=9.
 w=d['word9'];assert len(w)==n and set(w)<=set(range(9))and all(w[a]!=w[b]for a,b in F)
 assert not any(u>=n0 for u,v in F)
 for i,h in enumerate(d['history'],n0):
  w=h['word'];assert h['receiver']==i and len(w)==i and set(w)<=set(range(9))
  assert all(w[a]!=w[b]for a,b in F if b<i)
  C={a for a,b in F if b==i};assert len(C)==9 and sorted(C)==h['contacts']
  assert {w[u]for u in C}==set(range(9))
 print(f'{n}/{len(F)} exact nine, both layers; {n-n0} independent receivers each kill a prior live word')
check(json.loads(Path(__file__).with_name('graph.json').read_text()),33,174,[91,83])
check(json.loads(Path(__file__).with_name('three.json').read_text()),34,183,[92,91])
check(json.loads(Path(__file__).with_name('five.json').read_text()),36,201,[99,102])
