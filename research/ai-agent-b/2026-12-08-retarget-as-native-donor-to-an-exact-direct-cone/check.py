"""Independent standard-library replay of labelled planar rotations and colour equalities."""
import itertools as it,json,sys
from pathlib import Path

def edge(u,v):return tuple(sorted((u,v)))
def edges(U):return {edge(*f)for f in U}
def K(V):return set(it.combinations(sorted(V),2))
def component(V,E,x):
 N={u:set()for u in V}
 for u,v in E:
  assert u in N and v in N
  N[u].add(v);N[v].add(u)
 S={x};Q=[x]
 while Q:
  for y in N[Q.pop()]-S:S.add(y);Q.append(y)
 return S

def rotation(n,E,R):
 assert len(R)==n
 D={(i,j)for i,W in enumerate(R)for j in W}
 assert len(D)==2*len(E) and edges(D)==E
 assert all(0<=i<n and 0<=j<n and i!=j and (j,i) in D for i,j in D)
 assert len(D)==sum(map(len,R))
 F=sum(not W for W in R)
 while D:
  u,v=start=min(D)
  while (u,v)in D:
   D.remove((u,v));C=R[v];u,v=v,C[(C.index(u)+1)%len(C)]
  assert (u,v)==start;F+=1
 U=set(range(n));c=0
 while U:
  U-=component(range(n),E,min(U));c+=1
 assert n-len(E)+F==2*c

def word(n,E,w,k=9):
 assert len(w)==n and all(w[u] in range(k)for u in range(n))
 assert all(w[u]!=w[v]for u,v in E)

def kcolour(V,E,k,pair=None):
 V=sorted(V)
 if pair:
  x,y=sorted(pair);assert edge(x,y)not in E
  E=edges((x if u==y else u,x if v==y else v)for u,v in E);V.remove(y)
 N={u:set()for u in V}
 for u,v in E:N[u].add(v);N[v].add(u)
 B={u:0 for u in V}
 # Degree and forbidden-hue priority, trying only one unused hue.
 def rec(T,used):
  if not T:return True
  v=max(T,key=lambda u:(B[u].bit_count(),len(N[u]&T),len(N[u]),-u));b=B[v]
  for c in range(min(k,used+1)):
   m=1<<c
   if b&m:continue
   Q={u for u in N[v]&T if not B[u]&m}
   for u in Q:B[u]|=m
   if rec(T-{v},max(used,c+1)):return True
   for u in Q:B[u]^=m
  return False
 return rec(set(V),0)

def hereditary(T,P,E):
 k=len(T);assert P[0]==-1 and all(0<=P[j]<j for j in range(1,k))
 Kids=[[]for _ in T];owned=[set()for _ in T];present=set()
 for j,V in enumerate(T):
  sep=V&T[P[j]]if P[j]>=0 else set();assert V&present==sep
  present|=V
  if j:Kids[P[j]].append(j)
 edge_rem=E.copy()
 for j,V in enumerate(T):
  owned[j]=K(sorted(V))&edge_rem;edge_rem-=owned[j]
 assert not edge_rem
 tab=[None]*k;low=-10**9
 for b in reversed(range(k)):
  V=sorted(T[b]);idx={u:i for i,u in enumerate(V)};p=sorted(T[b]&T[P[b]])if b else [];ptr=[idx[u]for u in p]
  kidmaps=[(j,[idx[u]for u in sorted(T[j]&T[b])])for j in Kids[b]]
  def proj(M,A):return sum(((M>>j)&1)<<q for q,j in enumerate(A))
  fresh=sum(1<<i for i,u in enumerate(V)if u not in p)
  W=[0]*len(V)
  for u,v in owned[b]:W[idx[v]]|=1<<idx[u];W[idx[u]]|=1<<idx[v]
  val=[0]*(1<<len(V));out=[[low]*4 for _ in range(1<<len(p))]
  for m in range(1<<len(V)):
   if m:
    b0=m&-m;i=b0.bit_length()-1;S=m^b0;val[m]=val[S]+(W[i]&S).bit_count()
   f=(fresh&m).bit_count();A=[low]*4;A[min(3,f)]=val[m]-6*f
   for j,J in kidmaps:
    B=tab[j][proj(m,J)];C=[low]*4
    for u in range(4):
     if A[u]<=low:continue
     for v in range(4):
      if B[v]>low:
       w=min(3,u+v);C[w]=max(C[w],A[u]+B[v])
    A=C
   C=out[proj(m,ptr)]
   for u in range(4):C[u]=max(C[u],A[u])
  tab[b]=out
 return tab[0][0]

def splitpent(V,E):
 V=set(V);A={u for u in V if sum(u in f for f in E)==len(V)-1}
 B=V-A;F=E&K(B)
 assert len(A)==6 and len(B)==5
 assert len(component(B,F,min(B)))==5 and all(sum(v in f for f in F)==2 for v in B)
 assert E==K(A)|F|{edge(a,b)for a,b in it.product(A,B)}

def check(J):
 z=J['target'];E=edges(z['edges']);n=z['n'];P=[edges(J['edges_part1']),edges(J['edges_part2'])]
 p=z['probe'];V=z['actual_old_labels'];ids={v:i for i,v in enumerate(V)}
 C={ids[v]for v in z['old_caps']};H=E&K(C);whole=H.copy();assert len(C)==11 and n==32 and len(E)==179
 steps=z['actual_retargeted_steps'];seen=set(C)
 for s in steps:
  x,y=map(ids.get,s['new_seam']);W=set(map(ids.get,s['V']));L=set(map(ids.get,s['left']));R=set(map(ids.get,s['right']))
  assert L|R==W and L and R and not L&R and not W&seen and {x,y}<=C and edge(x,y)not in H
  H.add(edge(x,y));seen|=W
  D=E&K(W);actual=E&K(W|{x,y})
  assert actual==D|{edge(x,w)for w in L}|{edge(y,w)for w in R}
  splitpent(W|{x},D|{edge(x,w)for w in W});whole|=actual
 splitpent(C,H)
 assert seen==set(range(n))-{p} and E==whole|{edge(p,v)for v in seen}
 # In eight colours either split cap forces its two old endpoints
 # to differ. Restoring both yields the old K6 joined to C5 (rank 9).
 # The genuine universal vertex therefore raises the rank to ten.
 word(n,E,z['colouring10'],10)
 assert not P[0]&P[1] and P[0]|P[1]<=E and len(P[0]|P[1])==173
 for W,U in zip(P,J['partial_rotations'],strict=True):rotation(n,W,U)
 H=hereditary(list(map(set,z['maps'])),[-1,0,0],E)
 assert H==z['inherited_euler']==[0,-6,-11,-13]
 print(n,len(E),'exact ten; partial',list(map(len,P)),'max induced score',H[3])

if __name__=='__main__':
 for F in sys.argv[1:]:check(json.loads(Path(F).read_text()))
