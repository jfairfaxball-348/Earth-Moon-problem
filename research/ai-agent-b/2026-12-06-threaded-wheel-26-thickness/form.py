"""Generate the necessary two-planar-page geometry CNF for graph.json."""
import collections,itertools as I,json
from pathlib import Path
import networkx as nx
from pysat.card import CardEnc,EncType
from pysat.formula import CNF
it=I

def edge(p,q):return tuple(sorted((p,q)))

def setup(n,E):
 U=sorted(E);I={e:i+1 for i,e in enumerate(U)};top=len(U);limit=3*n-6;slack=2*limit-len(U)
 assert n>=4 and slack>=0 and all(0<=u<v<n for u,v in I)
 C=[[I[U[0]]]];W=collections.defaultdict(list);gaps=[];tags={}
 def fresh():
    nonlocal top
    top+=1;return top
 def card(A,b,low=False,gate=None):
    nonlocal top
    if low and b>len(A) or not low and b<0:C.append([] if gate is None else [-gate]);return
    if low and b<=0 or not low and b>=len(A):return
    H=(CardEnc.atleast if low else CardEnc.atmost)(lits=A,bound=b,top_id=top,encoding=EncType.seqcounter)
    top=max(top,H.nv);C.extend(H.clauses if gate is None else [[-gate,*v] for v in H.clauses])
 for z in it.combinations(range(n),3):
    A=tuple(it.combinations(z,2))
    if not all(e in I for e in A):continue
    f=fresh();tags[z]=f;a,b,c=(I[e] for e in A)
    C.extend([[-f,-a,b],[-f,a,-b],[-f,-a,c],[-f,a,-c]])
    for e in A:W[e].append(f)
 for e,x in I.items():
    a,b=fresh(),fresh()
    C.append([-b,a]);gaps.extend((a,b))
    L=W[e]+[a,b];card(L,2);card(L,2,True)
 card(gaps,4*slack)
 card(list(I.values()),limit);card([-v for v in I.values()],limit)
 for v in range(n):
    A=[x for e,x in I.items() if v in e]
    for sig in (1,-1):card([sig*x for x in A],3-slack,True)
 return I,C,slack,tags

def graph(n,E):G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(E);return G

def static(n,E,J):
 X=[set() for _ in range(n)]
 for u,v in E:X[u].add(v);X[v].add(u)
 def motif(T):
   z=tuple(sorted(J[e] for e in T));return [list(z),[-i for i in z]]
 D=[];S=collections.Counter();seen=set()
 for Q in nx.find_cliques(graph(n,E)):
    for A in I.combinations(sorted(Q),5):
       if A in seen:continue
       seen.add(A);D.extend(motif(I.combinations(A,2)));S['K5']+=1
 for A in I.combinations(range(n),3):
    V=sorted(X[A[0]]&X[A[1]]&X[A[2]])
    for B in I.combinations(V,3):
       if A>=B:continue
       D.extend(motif(edge(u,v) for u,v in I.product(A,B)));S['K33']+=1
 return D,dict(S)

def oriented(n,E,C,F):
 top=max(abs(x) for r in C for x in r);O={}
 for T in sorted(F):top+=1;O[T]=top
 inc=collections.defaultdict(list)
 for T in sorted(F):
    u,v,w=T
    for a,b in ((u,v),(v,w),(w,u)):inc[edge(a,b)].append((T,a<b))
 for E0 in inc.values():
    for (A,x),(B,y) in I.combinations(E0,2):
       a=O[A];b=O[B];f=F[A];g=F[B]
       # Two chosen faces sharing a directed edge must traverse it
       # oppositely on an orientable plane/sphere.
       s=b if x==y else -b
       C.extend([[-f,-g,a,s],[-f,-g,-a,-s]])
 N=0
 if n>4:
    for A in I.combinations(range(n),4):
       X=tuple(I.combinations(A,3))
       if not all(T in F for T in X):continue
       C.append([-F[T] for T in X]);N+=1
 return N

def permits(n,E,I,C):
    Z=sorted(I);A=[set() for _ in range(n)]
    for u,v in E:A[u].add(v);A[v].add(u)
    top=max(abs(x) for a in C for x in a);pairs=[]
    for a,b in it.combinations(range(n),2):
       if A[a]-{b}!=A[b]-{a}:continue
       p=list(range(n));p[a],p[b]=p[b],p[a]
       assert {edge(p[u],p[v]) for u,v in Z}==set(Z)
       W=[(I[u,v],I[edge(p[u],p[v])]) for u,v in Z if (u,v)!=edge(p[u],p[v])]
       if not W:continue
       top+=1;prev=top;C.append([prev])
       for x,y in W:
          C.append([-prev,x,-y]) # at first difference keep lexicographically larger
          top+=1;q=top
          C.extend([[-q,prev],[-q,-x,y],[-q,x,-y],[-prev,x,y,q],[-prev,-x,-y,q]])
          prev=q
       pairs.append((a,b))
    return pairs

if __name__=='__main__':
 import argparse
 p=argparse.ArgumentParser();p.add_argument('graph',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
 q=json.loads(a.graph.read_text());n=q['n'];E=set(map(tuple,q['edges']))
 D,C,slack,F=setup(n,E);X,S=static(n,E,D);C+=X;nc=oriented(n,E,C,F);A=permits(n,E,D,C)
 assert n==26 and len(E)==142 and slack==2 and len(C)==51636 and len(A)==35 and nc==408
 U=q['proper10'];assert set(U)==set(range(10)) and all(U[v]!=U[w] for v,w in E)
 CNF(from_clauses=C).to_file(str(a.output))
