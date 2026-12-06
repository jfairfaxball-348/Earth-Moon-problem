"""Regenerate the ten necessary geometry formulas and validate native cuts."""
import collections,gzip,itertools as I,json
import networkx as nx
from pathlib import Path
from pysat.formula import CNF
from pysat.card import CardEnc,EncType
it=I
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

def form(n,E):
 D={e:i+1 for i,e in enumerate(sorted(E))};top=len(D);S=2*(3*n-6)-len(E);C=[[1]]
 assert n>=4 and 0<=S<=2
 NG=[set() for _ in range(n)]
 for u,v in E:NG[u].add(v);NG[v].add(u)
 U=sorted(e for e in I.combinations(range(n),2) if e in E or S and len(NG[e[0]]&NG[e[1]])>=3-S)
 def fresh():
  nonlocal top
  top+=1;return top
 def card(A,b,mode='both',g=None):
  nonlocal top
  if b<0 or mode!='low' and len(A)<0:raise AssertionError
  if b>len(A) and mode!='high':
   C.append([] if g is None else [-g]);return
  if mode=='high' and b>=len(A) or mode=='low' and not b:return
  f={'both':CardEnc.equals,'high':CardEnc.atmost,'low':CardEnc.atleast}[mode]
  O=f(A,bound=b,top_id=top,encoding=EncType.seqcounter)
  top=max(top,O.nv);C.extend(O.clauses if g is None else [[-g,*v] for v in O.clauses])
 QR=[];FR=[];slots=[]
 for j in (0,1):
  Q={};VT={}
  for e in U:
   fill=bool(S and len(NG[e[0]]&NG[e[1]])>=3-S)
   if fill:VT[e]=fresh();slots.append(VT[e])
   if e in D:
    v=D[e]*(1 if j==0 else -1)
    if not fill:
     Q[e]=fresh();C.extend([[-v,Q[e]],[-Q[e],v]])
    else:
     q=fresh();Q[e]=q;t=VT[e]
     C.extend([[-v,q],[-t,q],[-q,v,t],[-v,-t]])
   else:Q[e]=VT[e]
  card(list(Q.values()),3*n-6)
  for u in range(n):card([v for e,v in Q.items() if u in e],3,'low')
  F={};W=collections.defaultdict(list)
  for Z in I.combinations(range(n),3):
   X=tuple(I.combinations(Z,2))
   if not all(y in Q for y in X) or sum(y not in D for y in X)>S:continue
   f=fresh();F[Z]=f
   for e in X:
    C.append([-f,Q[e]]);W[e].append(f)
  for e,v in Q.items():card(W[e],2,'both',v)
  QR.append(Q);FR.append(F)
 card(slots,S)
 X,M=static(n,E,D);C+=X
 A=[]
 for F in FR:A.append(oriented(n,E,C,F))
 P=permits(n,E,D,C)
 return D,QR,FR,C,dict(slack=S,virtual_slots=len(slots),K5=M.get('K5',0),K33=M.get('K33',0),tetrahedra=A,twins=len(P),clauses=len(C))

def graph(n,E):
 G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(E);return G

def edge(u,v):return tuple(sorted((u,v)))

def verify_literal_core(n,K):
 assert not nx.check_planarity(graph(n,K))[0]

def make(q,s,thin=False):
 n=q['n'];E={tuple(e) for e in q['edges']}
 assert s['state']=='closed'
 if thin:
  D,Q,_,C,S=form(n,E)
  for r in s['cuts']:
   j=r['page'];assert j in (0,1);K=set(map(tuple,r['edges']))
   verify_literal_core(n,K)
   if r['type']=='literal':
    assert K<=E;C.append([(-1 if j==0 else 1)*D[e] for e in sorted(K)])
   else:
    assert r['type']=='augmentation' and K<=set(Q[j]);C.append([-Q[j][e] for e in sorted(K)])
  return C
 D,C,z,F=setup(n,E);X,_=static(n,E,D);C+=X;oriented(n,E,C,F);permits(n,E,D,C)
 R={f:t for t,f in F.items()}
 for r in s['cuts']:
  j=r['page'];assert j in (0,1);a=-1 if j==0 else 1
  if 'K' in r:
   K=set(map(tuple,r['K']));assert K<=E;verify_literal_core(n,K)
   C.append(sorted(a*D[e] for e in K))
  else:
   u,v=r['vertex'],r['outer'];X=set(r['cycle']);assert u not in X and v not in X|{u} and edge(u,v) in E
   W=set(r['faces']);assert all(u in R[f] for f in W)
   Y=[tuple(z for z in R[f] if z!=u) for f in W]
   G=nx.Graph();G.add_edges_from(Y);assert set(G)==X and nx.is_connected(G) and all(G.degree(x)==2 for x in X)
   assert len(W)==len(Y)==len(X)
   # Faces of a triangulated planar page that exhaust a closed link
   # leave no place for a further edge at this vertex.
   C.append(sorted([*[-f for f in W],a*D[edge(u,v)]]))
 return C

if __name__=='__main__':
 import argparse
 p=argparse.ArgumentParser();p.add_argument('--case',type=int,required=True);p.add_argument('--cnf',type=Path,required=True);a=p.parse_args()
 with gzip.open(Path(__file__).with_name('scopes.json.gz'),'rt') as f:R=json.load(f)
 g=next(q for q in R if q['index']==a.case);C=make(g['graph'],g['status'],g['thin'])
 CNF(from_clauses=C).to_file(str(a.cnf));print(a.case,len(C),len(g['status']['cuts']))
