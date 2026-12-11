"""Verify a true quota transfer after closing zero, one, or two actual gaps."""
import itertools as I,json
from collections import Counter
from pathlib import Path
from rotation_replay import verify_pages,edge
D=Path(__file__).parent
def pairs(L):return [tuple(x)for x in L]
def K(V):return set(I.combinations(sorted(V),2))
def modes(n,E,L,R,k):
 N=[set()for _ in range(n)]
 for u,v in E:N[u].add(v);N[v].add(u)
 V=sorted(range(n),key=lambda u:(-len(N[u]),u));C=[-1]*n;out=Counter()
 def go(j,d):
  if j==n:
   i=sum((C[a]==C[b])<<j for j,(a,b)in enumerate(L))
   p=sum((C[a]==C[b])<<j for j,(a,b)in enumerate(R))
   out[i,p]+=1
   return
  u=V[j];F={C[v]for v in N[u]}
  for c in range(min(k,d+1)):
   if c in F:continue
   C[u]=c;go(j+1,max(d,c+1))
  C[u]=-1
 go(0,0)
 return out
A,split,pruned,charts=json.loads((D/'drawings.json').read_text())
P=verify_pages(A);F=set.union(*P)
H=set(pairs(A['holes']));assert F==K(range(12))-H and len(H)==6
assert len({u for p in H for u in p})==12
S=set(edge(*q)for q in split);assert S<=H and len(S)==2
M={a:12+i for i,(a,b)in enumerate(split)}
Q0=P[0]|{edge(b,M[a])for i,(a,b)in enumerate(split)if pruned>>i&1}
Q1={edge(M.get(a,a),M.get(b,b))for a,b in P[1]}|{edge(a,b)for i,(a,b)in enumerate(split)if not pruned>>i&1}
U={edge(a,M[a])for a,b in split}
assert len(Q0|Q1)==62
for d in charts:
 P=verify_pages(d);E=set.union(*P);assert d['n']==14
 assert U==set(pairs(d['input_flags']))
 closed=set(pairs(d['closed']));assert closed<=H-S
 assert E==Q0|Q1|closed
 assert set(pairs(d['output_flags']))==(H-S)-closed
 assert all(d['word'][u]!=d['word'][v]for u,v in E)
 O=modes(14,E,d['input_flags'],d['output_flags'],9)
 assert O and all(k.bit_count()>=i.bit_count()+1 for i,k in O)
 if len(closed)==2:
  assert set(O)=={(0,1),(0,2),(0,3),(1,3),(2,3)}
  assert modes(14,E,d['input_flags'],d['output_flags'],8) and not modes(14,E,d['input_flags'],d['output_flags'],7)
 print('native',14,len(E),list(map(len,P)),'closed',sorted(closed),'exact ordinary-nine masks',sorted(O),'normalized words',sum(O.values()))
