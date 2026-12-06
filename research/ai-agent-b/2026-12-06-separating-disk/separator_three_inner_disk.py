"""A three-inner polygon atlas with distinguished centre having >=2 boundary neighbours.

At least six cross edges occur in a triangulated b-gon with three
interior vertices: subtract the outerplanar (2b-3) and interior (3)
capacities from the disk's (2b+6) edges. Some interior therefore has
two or more boundary neighbours. The three free bank labels may be
permuted to give it the first label. Boundary spokes from the centre
divide the disk into sectors. The ordered inner neighbours in a
sector lie along its recessed boundary, and all nonneighbours
remain strictly inside that sector.
"""
import argparse,collections,itertools as it,json
from pathlib import Path
from fast_planarity import check as planar
from separator_outer_disk import polygon,edge
from separator_one_inner_disk import one_inner
from separator_two_inner_disk import two_inner,arcs

def subdraw(W,T):
    if len(W)<3:return () if T else (frozenset({edge(*W)}),)
    if len(T)==0:return polygon(W)
    if len(T)==1:return tuple(one_inner(W,T[0]))
    if len(T)==2:return tuple(two_inner(W,*T))
    assert False

def sector(W,T,x):
    for i in range(len(T)+1):
       for A in it.permutations(T,i):
          Z=tuple(sorted(set(T)-set(A)));B=W+A
          X={edge(x,u) for u in A}
          if i and len(B)<3:continue
          for P in subdraw(B,Z):
             yield P|X

def three_inner(B,x,y,z):
    for k in range(2,len(B)+1):
       for I in it.combinations(range(len(B)),k):
          A=arcs(B,I);star={edge(x,B[j]) for j in I}
          for l,r in it.product(range(k),repeat=2):
             T=[[] for _ in range(k)];T[l].append(y);T[r].append(z)
             L=[tuple(sector(W,Q,x)) for W,Q in zip(A,T)]
             for P in it.product(*L):yield frozenset(star.union(*P))

def run(n,E,S,U,v):
    S=set(S);U=sorted(U);Z=set(U);T=S|Z
    local={e for e in E if set(e)<=T};B={e for e in local if set(e)<=S}
    assert len(B)==4 and all(sum(w in e for e in B)==2 for w in S)
    assert local==B|set(it.combinations(U,2))|{edge(a,b) for a in S for b in U}
    a,c=sorted(w for w in S if edge(w,v) in B);b=next(iter(S-{v,a,c}));x,y,z=U[-3:]
    L=(a,b,c,*U[:-3]);M={edge(v,j) for j in (Z-{x,y,z})|{a,c}};V=set(T)
    A=set();good=[];S0=collections.Counter()
    for R in three_inner(L,x,y,z):
       if R in A:S0['repeated_labelled_graphs']+=1;continue
       A.add(R)
       if len(R|M)!=3*len(T)-7:S0['degenerate']+=1;continue
       S0['distinct_graphs']+=1
       if not R<=local:S0['missing_diagonal']+=1;continue
       Y=local-R-M
       if not planar(V,Y):S0['nonplanar_blue']+=1;continue
       assert planar(V|{n},R|M|{edge(n,g) for g in S})
       good.append({'red':sorted(R|M),'blue':sorted(Y)})
       S0['planar_blue']+=1
    return {'port':v,'inner_non_neighbours':[x,y,z],'polygon_order':L,'counts':dict(S0),'local_splits':good}

def main():
 p=argparse.ArgumentParser();p.add_argument('input');p.add_argument('--out',required=True)
 p.add_argument('--shore',nargs='+',type=int,required=True);p.add_argument('--ports',nargs=4,type=int,required=True)
 a=p.parse_args();D=Path(a.out);D.mkdir(exist_ok=True);H=json.load(open(a.input));n=H['n'];E=set(map(tuple,H['edges']))
 r=run(n,E,a.ports,a.shore,min(a.ports))
 (D/'three-inner-case.json').write_text(json.dumps(r,separators=(',',':'))+'\n')
 print({k:v for k,v in r.items() if k!='local_splits'})
if __name__=='__main__':main()
