#!/usr/bin/env python3
"""Bounded native remesh lane. Requires networkx and python-sat."""
import itertools as I
import json, random, sys, time
from collections import Counter, deque
from pathlib import Path
import networkx as nx
from pysat.card import CardEnc
from pysat.solvers import Solver
from reserved_support_core import peel

def e(a,b):
 return tuple(sorted((a,b)))

def graph(V,E):
 G=nx.Graph()
 G.add_nodes_from(V)
 G.add_edges_from(E)
 return G

def check(V,E):
 return nx.check_planarity(graph(V,E))[0]

def chart(E,n):
 ok,P=nx.check_planarity(graph(range(n),E))
 assert ok
 return [list(P.neighbors_cw_order(v)) for v in range(n)]

def cnf(n,E,K):
 f=lambda u,c:1+9*u+c
 C=[[f(u,c)for c in range(9)]for u in range(n)]
 C+=[[-f(u,c),-f(u,j)]for u in range(n)for j,c in I.combinations(range(9),2)]
 C+=[[-f(u,c),-f(v,c)]for u,v in E for c in range(9)]
 assert set(I.combinations(K,2))<=E
 C+=[[f(u,j)]for j,u in enumerate(K)]
 return C,f
def recol(s,f,n):
 X=set(s.get_model());return [next(c for c in range(9)if f(u,c)in X)for u in range(n)]
def neq(f,p):
 u,v=p;return [[-f(u,c),-f(v,c)]for c in range(9)]


def face_occurrence_chords(n,Q,forbidden,rotations=None):
 D=[]
 for j,q in enumerate(Q):
  R=chart(q,n) if rotations is None else rotations[j]; M=nx.PlanarEmbedding()
  M.set_data(dict(enumerate(R)));s=set()
  F=[M.traverse_face(u,v,s)for u,v in M.edges()if (u,v)not in s];Z=[]
  for face in F:
   L=[]; k=len(face)
   for i,j in I.combinations(range(k),2):
    if j==i+1 or (i==0 and j==k-1) or face[i]==face[j]:continue
    f=e(face[i],face[j])
    if f not in forbidden:L.append((i,j,f))
   if L:Z.append(L)
  D.append(Z)
 return D


def escapes(n,E,w,uv):
    """Yield valid colourings of E+uv, where w is proper on E and w[u]=w[v]."""
    u,v=uv
    t=w[u];assert u!=v and t==w[v]
    N=[[] for _ in range(n)]
    for a,b in E:
        N[a].append(b);N[b].append(a)
    for c in range(9):
        if c==t:continue
        S={u};Q=deque([u])
        while Q:
            a=Q.popleft()
            for b in N[a]:
                if b not in S and w[b] in (t,c):
                    S.add(b);Q.append(b)
        if v in S:continue
        x=list(w)
        for a in S:x[a]=(c if w[a]==t else t)
        assert x[u]!=x[v] and all(x[a]!=x[b]for a,b in E)
        yield c,tuple(sorted(S)),x

def remesh(d,R,k,sec,ix):
 n=d['n'];V=range(n);P=[{tuple(f)for f in q}for q in d['pages']];E=P[0]|P[1];uv=tuple(d['reserve']);h=d['reserve_owner'];w=d['rank9_before'];S=peel(n,E)[0]
 assert set(uv)<=S
 T=time.monotonic()+sec;D=Counter();t={u for u in uv}
 N={v for v in V if all(tuple(sorted((v,u))) in E for u in uv)}
 Q=[q.copy()for q in P];remove=[]
 for k0,P0 in enumerate(P):
  forest={e(a,b)for a,b in nx.minimum_spanning_edges(nx.Graph(P0),data=False)}
  for j in range(k):
   opts=sorted(Q[k0]-{uv}-forest); R.shuffle(opts)
   if ix%3<2:
    opts.sort(key=lambda f:(-.63*sum(u in N for u in f)-.45*sum(u in t for u in f)+R.random()*2))
   f=opts[0];Q[k0].remove(f);remove.append(f)
 base=Q[0]|Q[1]
 rotations=[[[v for v in L if e(u,v)in q]for u,L in enumerate(chart(P[j],n))]for j,q in enumerate(Q)]
 A=face_occurrence_chords(n,Q,base,rotations);C=[];X={};YS=[[],[]];top=0
 for j,L in enumerate(A):
  for cc in L:
   F=[]
   for a,b,g in cc:
    if w[g[0]]==w[g[1]]:continue
    top+=1;X.setdefault(g,[]).append(top);F.append((a,b,g,top));YS[j].append((g,top))
   for (a,b,g0,z0),(c,d0,g1,z1)in I.combinations(F,2):
    if a<c<b<d0 or c<a<d0<b:C.append([-z0,-z1])
 if not set(remove)<=X.keys():return False
 for g,Z in X.items():C += [[-a,-b]for a,b in I.combinations(Z,2)]
 for v in sorted(S):
  k1=9-sum(v in f and set(f)<=S for f in base)
  if k1<=0:continue
  A0=[z for p,Z in X.items() if v in p and set(p)<=S for z in Z]
  if len(A0)<k1:return False
  W=CardEnc.atleast(A0,k1,top_id=top);top=max(top,W.nv);C+=W.clauses
 K=sorted(max(nx.find_cliques(nx.Graph(base)),key=len));B,f=cnf(n,base,K)
 index={g:9*n+i+1 for i,g in enumerate(sorted(X))}
 B += [[-x,*l]for e,x in index.items()for l in neq(f,e)]
 with Solver(name='cadical195',bootstrap_with=C)as master,Solver(name='cadical153',bootstrap_with=B)as bad:
  t0=[x if g in E else -x for g,L in X.items()for x in L];master.set_phases(t0)
  while time.monotonic()<T:
   master.conf_budget(19000);r=master.solve_limited()
   if r is None:D['master slices']+=1;continue
   if r is False:break
   M=set(master.get_model());added={g for g,L in X.items()if any(z in M for z in L)}
   P1=[q|{g for g,z in L if z in M}for q,L in zip(Q,YS)]
   E1=base|added
   assert not P1[0]&P1[1] and set(S)<=peel(n,E1)[0]
   D['native proposals']+=1
   found=False
   for c,W,V0 in escapes(n,E1-{uv},w,uv):
    K0=[z for (a,b),Z in X.items() if V0[a]==V0[b]for z in Z]
    assert all(z not in M for z in K0)
    master.add_clause(K0);found=True;D['Kempe escapes']+=1
   if found:continue
   D['all Kempe routes']+=1
   bad.conf_budget(72000);r=bad.solve_limited(assumptions=[index[g]for g in added])
   if r is None:
    D['unknown exact status']+=1;break
   if r is False:
    assert all(check(V,sorted(q))for q in P1)
    assert all(w[a]!=w[b]for a,b in E1-{uv})
    z=dict(n=n,pages=[sorted(q)for q in P1],rot=[chart(q,n)for q in P1],reserve=uv,reserve_owner=h,rank9_before=w,core=sorted(S),removed=[a for a in remove if a not in E1])
    Path('CANDIDATE-reserved-polygon-remesh.json').write_text(json.dumps(z,separators=(',',':'))+'\n')
    print('NATIVE non-nine candidate; independently certify',n,uv,dict(D),flush=True);return True
   W=recol(bad,f,n);assert all(W[a]!=W[b]for a,b in E1)
   C0=[z for (a,b),Z in X.items()if W[a]==W[b]for z in Z]
   assert all(z not in M for z in C0);master.add_clause(C0);D['unconditional 9 escapes']+=1
 print('native polygon remesh',ix,n,uv,'removed',len(remove),'options',len(X),'outcome',r,dict(D),flush=True)
 return False


if __name__=='__main__':
 T=time.monotonic()+(float(sys.argv[1]) if len(sys.argv)>1 else 60)
 R=random.Random(571083)
 data=json.loads(Path(__file__).with_name('certificate.json').read_text())
 P=[d for d in data if set(d['reserve']) <= set(d['core'])]
 for k in [6,10,14,20]:
  for j,d in enumerate(P):
   for i in range(3):
    if time.monotonic()>=T:raise SystemExit
    if remesh(d,R,k,min(8,T-time.monotonic()),i+10*j+100*k):raise SystemExit
