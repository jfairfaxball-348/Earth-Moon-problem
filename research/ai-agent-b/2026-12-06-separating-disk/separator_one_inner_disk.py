"""Exact polygon-triangulation atlas for a port with one missing red spoke."""
from functools import lru_cache
import argparse,collections,itertools as it,json
import networkx as nx
from fast_planarity import check as planar
from pathlib import Path
from separator_outer_disk import polygon,edge

def one_inner(B,w):
    for k in range(3,len(B)+1):
       for Q in it.combinations(range(len(B)),k):
          P=[B[j] for j in Q];S=[(j,Q[(i+1)%k]) for i,j in enumerate(Q)]
          K={edge(u,w) for u in P}|{edge(P[i],P[(i+1)%k]) for i in range(k)}
          M=[polygon(B[i:j+1] if j>i else B[i:]+B[:j+1]) for i,j in S]
          for L in it.product(*M):yield frozenset(K.union(*L))

def run(n,E,S,U,v):
    S=set(S);U=sorted(U);Z=set(U);T=S|Z
    local={e for e in E if set(e)<=T};B={e for e in local if set(e)<=S}
    assert len(B)==4 and all(sum(w in e for e in B)==2 for w in S)
    assert local==B|set(it.combinations(U,2))|{edge(a,b) for a in S for b in U}
    a,c=sorted(w for w in S if edge(w,v) in B);b=next(iter(S-{v,a,c}));w=U[-1]
    L=(a,b,c,*U[:-1]);M={edge(v,j) for j in (Z-{w})|{a,c}};V=set(T)
    A=set();good=[];S0=collections.Counter()
    for R in one_inner(L,w):
       assert R not in A;A.add(R);S0['all']+=1
       if not R<=local:S0['missing_diagonal']+=1;continue
       Y=local-R-M
       if not planar(V,Y):S0['nonplanar_blue']+=1;continue
       good.append({'red':sorted(R|M),'blue':sorted(Y)})
       assert planar(V|{n},R|M|{edge(n,g) for g in S})
       S0['planar_blue']+=1
    return {'port':v,'inner_non_neighbour':w,'polygon_order':L,'counts':dict(S0),'local_splits':good}

def main():
 p=argparse.ArgumentParser();p.add_argument('input');p.add_argument('--out',required=True)
 p.add_argument('--shore',nargs='+',type=int,required=True);p.add_argument('--ports',nargs=4,type=int,required=True)
 a=p.parse_args();D=Path(a.out);D.mkdir(exist_ok=True);H=json.load(open(a.input));n=H['n'];E=set(map(tuple,H['edges']))
 r=run(n,E,a.ports,a.shore,min(a.ports))
 (D/'one-inner-case.json').write_text(json.dumps(r,separators=(',',':'))+'\n')
 print({k:v for k,v in r.items() if k!='local_splits'})
if __name__=='__main__':main()
