"""Dependency-free replay for native cores whose nine-colourings have an alternating four-cycle."""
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
D=json.loads(Path(__file__).with_name('graphs.json').read_text())
for d in D:
 F,P=geom(d);n=d['n'];assert n==17
 assert all(pairs(r)&F for r in I.combinations(range(n),3))
 proper(F,d['word9'],17,9)
 C=[tuple(tuple(e)for e in x)for x in d['literal_C4_cover']]
 for a,b in C:
  assert not set(a)&set(b) and a not in F and b not in F
  assert all(edge(u,v)in F for u,v in I.product(a,b))
 # Ordinary nine on 17 alpha-two sites consists of a singleton and
 # eight nonedges. Enumerate all pairings without permuting palette names.
 V=(1<<n)-1;K=[V^(1<<v)for v in range(n)]
 for a,b in F:K[a]^=1<<b;K[b]^=1<<a
 def visit(M,L):
  if not M:yield L;return
  a=M&-M;M^=a;u=a.bit_length()-1;S=M&K[u]
  while S:
   b=S&-S;S^=b
   yield from visit(M^b,L|{edge(u,b.bit_length()-1)})
 s=0
 for u in range(n):
  for L in visit(V^(1<<u),set()):
   s+=1;assert any(a in L and b in L for a,b in C)
 assert s==d['exact_old_modes']
 print(f'17/{len(F)}: all {s} ordinary-nine matchings alternate a literal C4 from the certified {len(C)}-cycle list.')
