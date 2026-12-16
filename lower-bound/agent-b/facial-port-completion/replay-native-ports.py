"""Check the source face rotations, actual quotients and four-port assembly."""
import json,runpy
from itertools import combinations
from pathlib import Path
P=Path(__file__).resolve().parent
Y=runpy.run_path(str(P/'screen-face-ports.py'))
def read(f):return json.loads((P/(f+'.json')).read_text())
def edge(x):return tuple(sorted(x))
def check(G):
 n=G['n'];F=set(map(tuple,G['edges']));R=G['rot']
 assert len(F)==len(G['edges']) and all(0<=u<v<n for u,v in F)
 A=[set(map(tuple,p))for p in G['pages']];assert len(A)==2 and len(R)==2
 assert A[0].isdisjoint(A[1])and A[0]|A[1]==F
 w=G['word9'];assert G['status']=='CONTROL' and len(w)==n and all(0<=x<9 for x in w)
 assert all(w[u]!=w[v]for u,v in F)
 faces=[]
 for a,J in zip(A,R):
  assert len(J)==n and all(len(p)==len(set(p))for p in J)
  pending={(u,v)for a0,b in a for u,v in ((a0,b),(b,a0))}
  assert pending=={(u,v)for u,r in enumerate(J)for v in r}
  S=set(range(n));cycles=[]
  while S:
   u=min(S);S.remove(u);V=[u]
   for v in V:
    for w in J[v]:
     if w in S:S.remove(w);V.append(w)
   if len(V)==1:continue
   D={(v,w)for v in V for w in J[v]};m=len(D)//2;c=0
   while D:
    a0,b=z=min(D);T=[]
    while (a0,b)in D:
     D.remove((a0,b));T.append(a0);r=J[b];a0,b=b,r[(r.index(a0)+1)%len(r)]
    assert (a0,b)==z;cycles.append(T);c+=1
   assert len(V)-m+c==2
  faces.append(cycles)
 return A,faces
def norm(o):
 i=o.index(min(o));o=o[i:]+o[:i]
 return min(o,o[:1]+list(reversed(o[1:])))
def aperture(G):
 A,F=check(G);U=G['ports'];orders=[]
 for f,L in zip(G['faces'],F):
  assert len(f)==len(set(f))and set(U)<=set(f)
  assert any(norm(f)==norm(g)for g in L)
  orders.append([U.index(v)for v in f if v in U])
 return A,orders
A,B=[read(f'four-aperture-{i}')for i in range(2)];U=A['ports'];assert U==B['ports']
P0,O=aperture(A);P1,O1=aperture(B);assert all(norm(o)==norm(p)for o,p in zip(O,O1))
E=set.union(*P0);Z=[read(f'four-completion-{i}')for i in range(3)]
proper=[w for w in Y['RGS'](4)if all(w[i]!=w[j] for i,j in combinations(range(4),2)if edge((U[i],U[j]))in E)]
assert [tuple(z['pattern'])for z in Z]==proper
for z in Z:
 Q,_=check(z);m=z['quotient_map'];w=z['pattern'];assert len(m)==A['n'] and set(m)==set(range(z['n']))
 assert all((m[i]==m[j])==(i in U and j in U and w[U.index(i)]==w[U.index(j)])for i,j in combinations(range(A['n']),2))
 for i,T in enumerate(z['disk_chords']):assert Y['planar'](T,O[i])
 target=[{edge((m[a],m[b]))for a,b in P0[i]|{edge((U[x],U[y]))for x,y in z['disk_chords'][i]}if m[a]!=m[b]}for i in range(2)]
 assert set.union(*Q)==set.union(*target)and all(p<=t for p,t in zip(Q,target))
 assert all(edge((m[U[i]],m[U[j]]))in set.union(*Q) for i,j in combinations(range(4),2)if w[i]!=w[j])
 c=z['word9'];assert all(c[m[v]]!=c[m[u]]for u,v in E)
 print(z['pattern'],z['n'],len(z['edges']),list(map(len,Q)))
G=read('four-port-glue-54');Q,_=check(G);m=G['second_map'];assert len(m)==B['n'] and len(set(m))==B['n'] and set(m)&set(range(A['n']))==set(U)and all(m[v]==v for v in U)
T=[P0[i]|{edge((m[u],m[v]))for u,v in P1[i]}for i in range(2)]
assert set.union(*Q)==set.union(*T)and all(p<=t for p,t in zip(Q,T))
assert len({G['word9'][v]for v in U})==4
print('four-port assembly',G['n'],len(G['edges']),list(map(len,Q)))

G=read('five-aperture');H=read('five-completion');U=G['ports']
S,F=check(G);T,_=check(H);assert len(U)==5 and U==H['ports']
O=[]
for f,L in zip(G['cycles'],F):
 assert len(f)==len(set(f))and set(U)<=set(f) and any(norm(f)==norm(g) for g in L)
 O.append([u for u in f if u in U])
for i,C in enumerate(H['disk_chords']):
 assert T[i]==S[i]|set(map(tuple,C))and Y['planar'](C,O[i])
assert set(combinations(U,2))<=set.union(*T)and len({H['word9'][v]for v in U})==5
print('five-port completion',H['n'],len(H['edges']),list(map(len,T)))
