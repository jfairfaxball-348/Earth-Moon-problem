"""Recreate the necessary SAT formula for a saturated labelled donor zone."""
import argparse
import collections
import itertools as it
import json
from pathlib import Path

from pysat.card import CardEnc,EncType
from pysat.formula import CNF,IDPool

def edge(u,v):
    return tuple(sorted((u,v)))

e=edge

def encode(n,E,C,forced_cycles=(),forest_guides=()):
    I=IDPool();F=CNF()
    def bound(V,k):
        V=list(V)
        if k<0:F.append([])
        elif len(V)>k:F.extend(CardEnc.atmost(V,k,vpool=I,encoding=EncType.seqcounter).clauses)
    X={e:I.id()for e in sorted(E)}
    Y=[{e:I.id()for e in sorted(C[j])}for j in (0,1)]
    d=6*n-12-len(E);bound(it.chain(Y[0].values(),Y[1].values()),d)
    for cycle in forced_cycles:
        for j in (0,1):
            # If there is no added edge on this sheet, it is the
            # original triangulation and must contain this unique cycle.
            for e in cycle:F.append(list(Y[j].values())+[X[e]if not j else -X[e]])
    for separator,components,matching in forest_guides:
        for j in (0,1):
            # The original sheet cannot itself be triangulated.
            F.append(list(Y[j].values()))
            for e,v in Y[j].items():
                others=[w for w in Y[j].values()if w!=v]
                # Exactly one filler is insufficient if the separator
                # has no original edge on this sheet.
                F.append([-v,*others,*[X[f]if not j else -X[f]for f in separator]])
                crossing=e[0]in components and e[1]in components and components[e[0]]!=components[e[1]]
                # An internal edge cannot complete a cycle in a matching.
                if matching and not crossing:F.append([-v,*others])
    L=[];TR=[];V=range(n)
    for j in (0,1):
        h={e:x if not j else -x for e,x in X.items()}
        for e,y in Y[j].items():
            if e not in h:h[e]=y;continue
            x=h[e];z=I.id();F.extend([[-x,-y],[-x,z],[-y,z],[x,y,-z]]);h[e]=z
        L.append(h)
        bound(h.values(),3*n-6);bound((-x for x in h.values()),len(h)-3*n+6)
        Z=[set()for _ in V]
        for u,v in h:Z[u].add(v);Z[v].add(u)
        tri={};star=collections.defaultdict(list);slots=collections.defaultdict(list)
        for u in V:
            for v in sorted(x for x in Z[u] if x>u):
                for w in sorted(x for x in Z[u]&Z[v]if x>v):
                    t=I.id();tri[u,v,w]=t
                    for a,b in ((u,v),(u,w),(v,w)):
                        F.append([-t,h[a,b]]);star[a,b].append(t)
                    for a,b,c in ((u,v,w),(v,u,w),(w,u,v)):slots[a,b].append((c,t));slots[a,c].append((b,t))
        TR.append(tri)
        for e,literal in h.items():
            A=star[e];bound(A,2)
            if len(A)<2:F.append([-literal])
            else:
                for i in range(len(A)):F.append([-literal]+A[:i]+A[i+1:])
        # No complete 4-face tetrahedron may be an isolated surface component.
        for a,b,c in tri:
            for d in Z[a]&Z[b]&Z[c]:
                if d>c:F.append([-tri[a,b,c],-tri[a,b,d],-tri[a,c,d],-tri[b,c,d]])
        for u in V:bound((-h[edge(u,v)]for v in Z[u]),len(Z[u])-3)
        # A small forbidden planar bipartite block is cheap relative to many
        # pointless face assemblies. Large rejections are added geometrically.
        for A in it.combinations(V,3):
            D=set.intersection(*(Z[u]for u in A))
            for B in it.combinations(sorted(D),3):
                if A<B:F.append([-h[edge(u,v)]for u in A for v in B])
    return F,X,Y,L,TR


def build(q,zone_only=False):
  n=q['n'];E=set(map(tuple,q['edges']))
  D=set(q['donor_zone']) if 'donor_zone' in q else ({w for p0 in q['donors']for w in p0['clique']}|{w for p0 in q['donors']for f0 in p0['cycle']for w in f0}|set(q['regulators']))
  J={u:i for i,u in enumerate(sorted(D))};W=set(range(n))-D;H={f for f in E if set(f)<=D}
  assert len(H)==6*len(D)-12
  cn,Z,Y,L,F=encode(len(D),{e(J[u],J[v])for u,v in H},(set(),set()))
  if zone_only:return cn
  I=IDPool(start_from=cn.nv+1);X={f:Z[e(J[f[0]],J[f[1]])] if f in H else I.id()for f in sorted(E)}
  V=[{(u,v):I.id() for u in W for v in D}for j in (0,1)];triples=list(it.combinations(sorted(D),3))
  for j in (0,1):
   Z0=V[j];b=[u if j==0 else -u for u in X.values()]
   cn.extend(CardEnc.atmost(b,3*n-6,vpool=I,encoding=EncType.seqcounter).clauses)
   for u in W:
    A=[Z0[u,v]for v in sorted(D)];cn.extend(CardEnc.equals(A,3,vpool=I,encoding=EncType.seqcounter).clauses)
    for P0 in triples:
     T0=F[j].get(tuple(J[v]for v in P0));Z1=[-Z0[u,v]for v in P0]
     cn.append(Z1+([T0]if T0 is not None else []))
   for (u,v),k in X.items():
    h=k if j==0 else -k
    if u in W and v in W:
     for w in D:
      x=Z0[u,w];y=Z0[v,w];cn.extend([[-h,x,-y],[-h,-x,y]])
    elif u in W or v in W:
     if v in W:u,v=v,u
     cn.append([-h,Z0[u,v]])
  return cn

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('target',type=Path);p.add_argument('cnf',type=Path);p.add_argument('--zone-only',action='store_true');a=p.parse_args()
    z=json.loads(a.target.read_text());f=build(z.get('target',z),a.zone_only);f.to_file(str(a.cnf))
    print(len(f.clauses),f.nv)
