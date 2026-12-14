"""Standalone replay of mixed rank-six donor boards, a name-phase target and its partial native frame."""
import json,itertools as I,sys

def e(a,b):return tuple(sorted((a,b)))
def K(V):return set(I.combinations(sorted(V),2))
def join(A,B):return {e(a,b)for a,b in I.product(A,B)}
def edges(d):
 E=set(map(tuple,d['edges']));n=d['n']
 assert len(E)==len(d['edges'])and all(0<=a<b<n for a,b in E)
 return E
def geom(d):
 E=edges(d);n=d['n'];P=[set(map(tuple,p))for p in d['pages']]
 assert len(P)==2 and P[0]|P[1]==E and not(P[0]&P[1])
 assert len(d['rot'])==2
 for F,R in zip(P,d['rot']):
  assert len(R)==n and all(len(a)==len(set(a))for a in R)
  A={(a,b)for v,w in F for a,b in [(v,w),(w,v)]}
  assert A=={(u,v)for u,row in enumerate(R)for v in row}
  V=set(range(n))
  while V:
   u=V.pop();W=[u]
   for v in W:
    for a in R[v]:
     if a in V:V.remove(a);W.append(a)
   Q={a for a in A if a[0]in W};m=len(Q)//2;f=0
   while Q:
    s=z=next(iter(Q));f+=1
    while z in Q:
     Q.remove(z);x,y=z;z=y,R[y][R[y].index(x)-1]
    assert z==s
   if m:assert len(W)-m+f==2
 return E,P
def proper(E,n,w,k):
 assert len(w)==n and set(w)==set(range(k))and all(w[a]!=w[b]for a,b in E)
def colourable(Z,E,k):
 A={u:{v for v in Z if v!=u and e(u,v)in E}for u in Z};W={}
 def walk(t):
  if len(W)==len(Z):return True
  F={u:{W[v]for v in A[u]if v in W}for u in Z if u not in W}
  u=max(F,key=lambda u:(len(F[u]),len(A[u]),-u))
  for c in range(min(t+1,k)):
   if c not in F[u]:
    W[u]=c
    if walk(max(c+1,t)):return True
    W.pop(u)
  return False
 return walk(0)
def donor(d):
 E,P=geom(d);Z=d['z'];H=d['heads'];B=d['bank']
 F={e for e in E if set(e)<=set(Z)}
 assert F==set(map(tuple,d['donor']))
 assert len(H)==len(B)==2 and sorted(Z+H+B)==list(range(d['n']))
 assert K(H)|K(B)<=E
 assert all(any(q not in F for q in I.combinations(sorted(A),2))for A in I.combinations(Z,6))
 assert not colourable(Z,F,5)
 M={u:k for k,u in enumerate(Z)};proper({e(M[a],M[b])for a,b in F},len(Z),d['donor_word'],6)
 missing=join(Z,H+B)-E
 T=[tuple(a for a in H+B if e(a,u)in P[0])for u in Z]
 assert len(set(T))>1
 return d['n'],len(E),len(Z),len(F),len(missing),len(set(T)),[len(x)for x in P]
def template(A,root=11):
 return {(a,b)for a,b in K(range(12))if b>=5 or (a-b)%5 in (1,4)}-{(a,root)for a in A}
def phase(d):
 E=edges(d);n=d['n'];proper(E,n,d['word10'],10)
 Z=d['donor'];Q,R=d['Q'],d['R'];H=d['heads'];B=d['bank'];A=d['name_ports'];M=d['selector_maps'];S=d['open_arms']
 assert len(H)==2 and e(*H)not in E and join(A[0],A[1])<=E
 assert Z==Q+R and len(R)==5 and len(Q)+3+len(B)==8
 Z0=K(Q)|join(Q,R)|{e(a,b)for a,b in zip(R,R[1:]+R[:1])}
 assert {e for e in E if set(e)<=set(Z)}==Z0
 assert K(B)|join(B,Z)<=E
 V=set(Z+B+H)
 for j,q in enumerate(H):
  J={int(a):b for a,b in M[j].items()}
  assert J[11]==q and sorted(J[a]for a in S[j])==A[j] and len(set(J.values()))==12
  assert set(J.values())&V=={q};V|=set(J.values())
  assert {e(J[a],J[b])for a,b in template(S[j])}<=E
  # Endpoints of every permitted equality exclude every bank colour.
  assert all(e(q,b)in E or e(a,b)in E for a in A[j]for b in B)
  # Each donor uses a real edge or both actual name-support edges.
  assert all(e(q,u)in E or all(e(u,a)in E for a in A[j])for u in Z)
 assert V==set(range(n))
 # Restoring every omitted q/name edge in either selector gives rank ten:
 # K7 join C5. Hence each active q copies a bank-excluding name; the
 # complete actual cross-name link makes their hues distinct. The donor
 # must avoid those two, and the bank, so 6+2+2 colours are necessary.
 return n,len(E),[sum(e(h,z)not in E for z in Z)for h in H]
def partial(d):
 E,P=geom(d);proper(E,d['n'],d['word9'],9)
 H=d['heads'];N=d['names'];B=d['bank'];Z=list(d['donor'].values())
 assert join(N[0],N[1])<=E and e(*H)not in E
 for i,h in enumerate(H):
  J={a:a+12*i for a in range(12)};L=[a-12*i for a in N[i]]
  assert {e(J[a],J[b])for a,b in template(L)}<=E
  assert all(e(h,b)in E or e(a,b)in E for a in N[i]for b in B)
  assert all(e(h,u)in E or all(e(u,a)in E for a in N[i])for u in Z)
 return d['n'],len(E),[len(W)for W in P],len(Z)
def closure_input(d):
    phase(d)
    E=edges(d);H=d['heads'];N=d['name_ports'];B=d['bank'];Z=d['donor'];U=set(H+B+Z)
    assert len(U)==12 and len({f for f in E if set(f)<=U})==54
    assert e(*H) not in E and all(len(a)==2 for a in N)
    for i,R in enumerate(d['open_arms']):
        assert len(R)==2 and sum(a<5 for a in R)==1
        A=N[i];T=[z for z in U-set(H) if all(e(z,a)in E for a in A)]
        assert len(T)>=3 and set(A).isdisjoint(U)
        print('probe',H[i],'protected names',A,'common central supports',sorted(T))
    print('literal hypotheses for the twelve-site obstruction verified',d['n'],len(E))
if __name__=='__main__':
    from pathlib import Path
    closure_input(json.loads(Path(__file__).with_name('graph.json').read_text()))
