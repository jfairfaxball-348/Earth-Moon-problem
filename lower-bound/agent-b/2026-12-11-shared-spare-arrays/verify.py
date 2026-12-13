"""Exact palette capacity of two genuinely shared actual head arrays."""
import itertools as I,json
from pathlib import Path
from rotation_replay import verify_pages,edge
D=Path(__file__).parent
def K(U):return set(I.combinations(sorted(U),2))
def J(U,V):return {edge(u,v)for u,v in I.product(U,V)}
def proper(E,c,k):return all(0<=a<k for a in c) and all(c[u]!=c[v]for u,v in E)
def mask(c,L):return sum((c[u]==c[v])<<j for j,(u,v)in enumerate(L))
def make(z,match):
 L,R=z['bank_left'],z['bank_right'];a,b=z['palette'],z['readers']
 W=[None]*z['n'];i=0
 for u in L+R:W[u]=i;i+=1
 ax,bx=match if match else (None,None)
 if match:W[ax]=W[bx]=8
 for u,i in zip((u for u in a if u!=ax),R):W[u]=W[i]
 for u,i in zip((u for u in b if u!=bx),L):W[u]=W[i]
 return W
A,d=json.loads((D/'drawings.json').read_text())
for z in A:
 P=verify_pages(z);E=set.union(*P);L,R,Aa,Bb=[z[k]for k in ('bank_left','bank_right','palette','readers')]
 assert len(L)+len(R)==8 and z['n']==sum(map(len,(L,R,Aa,Bb)))
 assert set(L+R+Aa+Bb)==set(range(z['n']))
 assert E==K(L+R)|K(Aa)|K(Bb)|J(Aa,L)|J(Bb,R)
 assert proper(E,z['word'],8) and len(set(z['word']))==8
 F=sorted(J(Aa,Bb))
 W=make(z,None);assert proper(E,W,8) and mask(W,F)==0
 for i,t in enumerate(F):
  a,b=t if t[0]in Aa else t[::-1]
  W=make(z,(a,b))
  assert proper(E,W,9) and mask(W,F)==(1<<i)
 # Equal colours across the arrays must miss every vertex of the real K8.
 # There is only one such hue, and each head array is a clique.
 print(z['n'],len(E),list(map(len,P)),f'{len(Aa)} x {len(Bb)}',1+len(F),'exact modes')
P=verify_pages(d);E=set.union(*P);old=A[-1];L=old['bank_left'];R=old['bank_right'];S=d['old_labels'];M=dict(zip(S,range(len(S))))
F=[tuple(f)for f in d['flags']];F0=[edge(S[u],S[v])for u,v in F]
assert len(F)==3 and len(set(u for f in F for u in f))==6
Ua=sorted(set(u for f in F0 for u in f)&set(old['palette']));Ub=sorted(set(u for f in F0 for u in f)&set(old['readers']))
assert len(Ua)==len(Ub)==3
required=K(L+R)|K(Ua)|K(Ub)|J(Ua,L)|J(Ub,R)
assert {edge(M[u],M[v])for u,v in required}<=E
assert proper(E,d['word'],8) and len(E)==65
for i,f in enumerate([None]+F0):
 t=None if f is None else (f if f[0]in Ua else f[::-1])
 c=[make(old,t)[u]for u in S]
 assert proper(E,c,9) and mask(c,F)==(0 if i==0 else 1<<(i-1))
print('16/65 diagonal variant: four exact masks, both layers checked')
