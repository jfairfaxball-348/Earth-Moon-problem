"""Exact triangulation of a boundary polygon with two labelled inner vertices."""
import argparse,collections,itertools as it,json
from pathlib import Path
from fast_planarity import check as planar
from separator_outer_disk import polygon,edge
from separator_one_inner_disk import one_inner

def arcs(B,Q):
    return [B[j:k+1] if k>j else B[j:]+B[:k+1] for j,k in zip(Q,Q[1:]+Q[:1])]

def two_inner(B,x,y):
    for k in range(2,len(B)+1):
       for I in it.combinations(range(len(B)),k):
          A=arcs(B,I);star={edge(x,B[j]) for j in I};normal=[]
          for W in A:
             normal.append(tuple(R|{edge(W[0],W[-1])} for R in polygon(W)))
          for d,W in enumerate(A):
             # The second interior vertex lies in one of the sectors
             # of the spokes from x to polygon boundary neighbours.
             other=[m for i,m in enumerate(normal) if i!=d]
             for P in it.product(*other):
                U=star.union(*P)
                # As a neighbour of x, y replaces the closing chord
                # of this one sector by the two incident link edges.
                for R in polygon(W+(y,)):
                   yield frozenset(U|R|{edge(x,y)})
                if k<3 or len(W)<3:continue
                # Otherwise close the sector with the ordinary chord,
                # and triangulate the remaining polygon with y inside.
                for R in one_inner(W,y):
                   yield frozenset(U|R|{edge(W[0],W[-1])})

def run(n,E,S,U,v):
    S=set(S);U=sorted(U);Z=set(U);T=S|Z
    local={e for e in E if set(e)<=T};B={e for e in local if set(e)<=S}
    assert len(B)==4 and all(sum(w in e for e in B)==2 for w in S)
    assert local==B|set(it.combinations(U,2))|{edge(a,b) for a in S for b in U}
    a,c=sorted(w for w in S if edge(w,v) in B);b=next(iter(S-{v,a,c}));x,y=U[-2:]
    L=(a,b,c,*U[:-2]);M={edge(v,j) for j in (Z-{x,y})|{a,c}};V=set(T)
    A=set();good=[];S0=collections.Counter()
    for R in two_inner(L,x,y):
       if R in A:S0['repeated_labelled_graphs']+=1;continue
       A.add(R)
       if len(R|M)!=3*len(T)-7:S0['coincident_cross_sector_diagonal']+=1;continue
       S0['distinct_graphs']+=1
       if not R<=local:S0['missing_diagonal']+=1;continue
       Y=local-R-M
       if not planar(V,Y):S0['nonplanar_blue']+=1;continue
       good.append({'red':sorted(R|M),'blue':sorted(Y)})
       assert planar(V|{n},R|M|{edge(n,g) for g in S})
       S0['planar_blue']+=1
    return {'port':v,'inner_non_neighbours':[x,y],'polygon_order':L,'counts':dict(S0),'local_splits':good}

def main():
 p=argparse.ArgumentParser();p.add_argument('input');p.add_argument('--out',required=True)
 p.add_argument('--shore',nargs='+',type=int,required=True);p.add_argument('--ports',nargs=4,type=int,required=True)
 a=p.parse_args();D=Path(a.out);D.mkdir(exist_ok=True);H=json.load(open(a.input));n=H['n'];E=set(map(tuple,H['edges']))
 r=run(n,E,a.ports,a.shore,min(a.ports))
 (D/'two-inner-case.json').write_text(json.dumps(r,separators=(',',':'))+'\n')
 print({k:v for k,v in r.items() if k!='local_splits'})
if __name__=='__main__':main()
