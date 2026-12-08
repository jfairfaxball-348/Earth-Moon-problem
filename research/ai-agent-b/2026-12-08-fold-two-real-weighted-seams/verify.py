from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path
import sys
P=Path(__file__).resolve().parent
C=Path(sys.argv[1]) if len(sys.argv)>1 else P.parents[1]/'ai-agent-c/2026-12-08-sparse-weighted-overlap/certificate.json'
src=json.loads(C.read_text())['native']
z=json.loads((P/'certificate.json').read_text())
def edge(a,b):
 assert a!=b
 return tuple(sorted((a,b)))
def read(L):
 R={edge(*f)for f in L};assert len(R)==len(L);return R
def rotations(n,W,R):
 assert len(R)==n
 A=[set()for _ in range(n)]
 for u,v in W:A[u].add(v);A[v].add(u)
 for i,S in enumerate(A):assert S==set(R[i])and len(S)==len(R[i])
 V=set(range(n))
 while V:
  q=V.pop();Z={q};todo=[q]
  while todo:
   v=todo.pop()
   for u in A[v]&V:
    V.remove(u);Z.add(u);todo.append(u)
  D={(u,v)for u in Z for v in A[u]};m=len(D)//2
  if not m:continue
  f=0
  while D:
   a=min(D);t=a;f+=1
   while True:
    D.remove(t);u,v=t;L=R[v];t=(v,L[(L.index(u)-1)%len(L)])
    if t==a:break
  assert len(Z)-m+f==2
def independent_weight_histogram(n,E,W):
 N=[0]*n
 for u,v in E:N[u]|=1<<v;N[v]|=1<<u
 out={}
 def rec(U,s):
  out[s]=out.get(s,0)+1
  while U:
   t=U&-U;U^=t;v=t.bit_length()-1
   rec(U&~N[v],s+W[v])
 rec((1<<n)-1,0);return out
def clique_exists(n,E,k):
 def rec(S,k):
  if k==0:return True
  while len(S)>=k:
   u=S.pop()
   if rec([v for v in S if edge(u,v)in E],k-1):return True
  return False
 return rec(list(range(n)),k)
V=src['support'];U=set(V);o={v:i for i,v in enumerate(V)};p=z['phi']
assert len(V)==len(p)==31 and set(p)==set(range(29))
classes=[sorted(V[v]for v in range(31)if p[v]==r)for r in range(29)]
assert sorted(S for S in classes if len(S)>1)==[[25,76],[54,84]]
old={edge(o[u],o[v])for W in src['pages']for u,v in W if u in U and v in U}
weights=[src['weights'][v]for v in V]
q=[sum(weights[i]for i in range(31)if p[i]==u)for u in range(29)]
assert q==z['weights'] and sum(q)==49
E0,E1=map(read,z['pages']);E=E0|E1
assert (z['n'],len(E),len(E0),len(E1))==(29,148,75,73)
assert not E0&E1 and E=={edge(p[u],p[v])for u,v in old}
for T,R in zip((E0,E1),z['rotations']):rotations(29,T,R)
w=z['word'];assert len(w)==29 and set(w)<=set(range(9))and all(w[u]!=w[v]for u,v in E)
assert clique_exists(29,E,7) and not clique_exists(29,E,8)
a=independent_weight_histogram(31,old,weights);b=independent_weight_histogram(29,E,q)
assert max(a)==max(b)==6 and a[6]==975 and b[6]==503
D=z['exact_fractional_upper_denominator'];cover=[0]*29;mass=0
assert D>0
for t,S in z['exact_fractional_upper_classes']:
 assert t>0 and set(S)<=set(range(29)) and len(S)==len(set(S))
 assert not any(edge(u,v)in E for u,v in combinations(S,2))
 for u in S:cover[u]+=t
 mass+=t
assert min(cover)>=D and Fraction(mass,D)==Fraction(sum(q),max(b))==Fraction(49,6)
print('VERIFIED 29/148 native exact nine, exact fractional 49/6, clique 7, two real folds, 975 -> 503 independent weight-six classes')
