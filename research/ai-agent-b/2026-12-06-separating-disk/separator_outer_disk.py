"""Exhaust one four-disk case through exact Catalan polygon enumeration.

A port v red-complete to the k inner vertices has a link along the whole
interior in order. Removing v leaves a triangulation of the boundary
(a,b,c,inner_1,...,inner_k), a polygon with no inner vertices. In a
true-twin bank all k! permutations of this order are equivalent.
"""
from functools import lru_cache
import argparse,itertools as it,json
from pathlib import Path
import networkx as nx

def edge(u,v):return (u,v) if u<v else (v,u)
@lru_cache(None)
def polygon(a):
    if len(a)<=2:return (frozenset(),)
    O=set()
    for i in range(1,len(a)-1):
       X=a[:i+1];Y=a[i:];T={edge(a[0],a[i]),edge(a[i],a[-1]),edge(a[0],a[-1])}
       for P,Q in it.product(polygon(X),polygon(Y)):
          O.add(P|Q|T)
    return tuple(sorted(O,key=lambda z:sorted(z)))

def run(n,E,S,U,v):
    S=set(S);U=sorted(U);Z=set(U);T=S|Z
    local={e for e in E if set(e)<=T};B={e for e in local if set(e)<=S}
    assert len(B)==4 and all(sum(w in e for e in B)==2 for w in S)
    assert local==B|set(it.combinations(U,2))|{edge(a,b) for a in S for b in U}
    a,c=sorted(w for w in S if edge(w,v) in B);b=next(iter(S-{v,a,c}))
    # The k! possible orders are exactly transported by permutations of
    # the identical bank vertices, fixing all four boundary ports.
    L=(a,b,c,*U);K=polygon(L);M={edge(v,w) for w in Z|{a,c}}
    good=[];X=[]
    for R in K:
       if not R<=local:
          X.append({'status':'unavailable_diagonal','red_polygon':sorted(R)});continue
       Y=local-R-M
       val,G=nx.check_planarity(nx.Graph(sorted(Y)),counterexample=True)
       if val:
          H=nx.Graph(sorted(R|M|{edge(n,w) for w in S}))
          assert nx.check_planarity(H)[0] and len(R|M)==3*len(T)-7
          good.append({'red':sorted(R|M),'blue':sorted(Y)})
       else:
          Q=sorted(edge(u,w) for u,w in G.edges())
          assert not nx.check_planarity(nx.Graph(Q))[0]
          X.append({'status':'literal_nonplanar_blue','red_polygon':sorted(R),'obstruction':Q})
    return {'port':v,'disk_vertices':sorted(T),'polygon_order':L,'polygon_triangulations':len(K),
            'full_blue_placements':len(good),'witnesses_local':good,'rejected_splits':X}
def main():
 p=argparse.ArgumentParser();p.add_argument('input');p.add_argument('--out',required=True)
 p.add_argument('--shore',nargs='+',type=int,required=True);p.add_argument('--ports',nargs=4,type=int,required=True)
 a=p.parse_args();D=Path(a.out);D.mkdir(exist_ok=True);H=json.load(open(a.input));n=H['n'];E=set(map(tuple,H['edges']))
 r=run(n,E,a.ports,a.shore,min(a.ports))
 (D/'case.json').write_text(json.dumps(r,separators=(',',':'))+'\n')
 print({k:v for k,v in r.items() if k not in ('witnesses_local','rejected_splits')})
if __name__=='__main__':main()
