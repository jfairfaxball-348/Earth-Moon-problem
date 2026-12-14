"""Replay two native three-colour banks and the first literal graft obstructions."""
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
def bank(d,ports):
 E,P=geom(d);n=d["n"];S=set(range(n))-set(ports);F={e for e in E if set(e)<=S}
 proper(E,n,d["word9"],9);assert not colourable(sorted(S),F,8) and len(K(ports)&E)==1
 for u,v in I.combinations(ports,2):
  if e(u,v)in E:continue
  J={a:(u if a==v else a)for a in range(n)};G={e(J[a],J[b])for a,b in E}
  assert not colourable(sorted(set(J.values())),G,9)
 print("native three different colours with only one real comparison",n,len(E),list(map(len,P)))
 return E,F,S
def link(E,z):
 _,C,a,R=z
 assert len(C)==8 and a not in C and K(C)<=E
 assert {u for u in C if e(a,u)not in E}=={b for b,_ in R}
 for b,Q in R:
  assert len(Q)==8 and not set(Q)&(set(C)|{a}) and K(Q)<=E
  assert all(e(a,s)in E or e(b,s)in E for s in Q)
  assert any(e(a,s)in E for s in Q) and any(e(b,s)in E for s in Q)
if __name__=="__main__":
 from pathlib import Path
 D=json.loads(Path(__file__).with_name("graph.json").read_text());A=D["initial"];N=A["old_probes"]+[A["new_probe"]];E,_,_=bank(A,N)
 assert (A["n"],len(E))==(20,98)
 B=D["trimmed"];L=B["ports"];G,F,S=bank(B,L)
 assert (B["n"],len(G),len(F))==(14,69,50)
 # In the compact chart both nonadjacent probe pairs cover the literal
 # common nine-chromatic old floor. A merged hue would leave eight for it.
 for u,v in I.combinations(L,2):
  if e(u,v)not in G:assert all(e(u,x)in G or e(v,x)in G for x in S)
 C=D["target"];T=edges(C);U=C["reader"];R=set(map(tuple,C["reader_edges"]));assert T==E|R|join(N,U)
 assert len(U)==9 and not colourable(U,R,6);proper(T,C["n"],C["word10"],10);link(T,C["link"])
 print("abstract exact-ten first bank join (29/156) excluded by literal K9 linking")
 O=D["overlap"];F=edges(O);S=set(O["euler_witness"]);m=len({e for e in F if set(e)<=S})
 assert m>6*len(S)-12;proper(F,O["n"],O["word10"],10)
 print("one literal real-overlap shape, induced subset",len(S),m,"over Euler")
