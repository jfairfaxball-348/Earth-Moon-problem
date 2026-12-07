"""Literal and chromatic replay for a guarded wing that is part of the frame."""
import argparse,itertools as it,json
from pathlib import Path
from audit_asymmetric_apex import H11,e,color,planarity
def clique(A):
    return {e(u,v)for u,v in it.combinations(sorted(A),2)}
def check(z):
    q=z['target'];n=q['n'];h=q['apex'];g=q['guard'];C=q['centres'];E=set(map(tuple,q['edges']))
    P0=[set(map(tuple,W))for W in q['actual_source_pages']]
    planarity(P0,45);E0=set.union(*P0);color(q['actual_source_colour'],9,45,E0)
    M0=q['physical_source_map'];assert len(M0)==45 and [M0[u]for u in q['source_centres']]==C
    G={e(M0[u],M0[v])for u,v in E0};assert G<=E
    for W,c in zip(q['donors'],C,strict=True):
        W=set(map(tuple,W));V=H11(W,h);assert W<=G and all(e(u,g)in G or e(u,c)in G for u in V)
    F=set(map(tuple,q['initial']));V={u for f in F for u in f};assert len(V)==10 and H11(F|{e(h,u)for u in V},h)==V|{h}
    assert set(q['old_wing_holes'])=={u for u in V if e(g,u)not in G}and set(q['old_wing_holes'])<set(C)
    for (u,v),W,A in q['trace']:
        U=set(W);B=set(A);assert len(U)==7 and B and B<U and V.isdisjoint(U)
        F.remove(e(u,v));F|=clique(U)|{e(u,x)for x in B}|{e(v,x)for x in U-B};V|=U
    assert F==set(map(tuple,q['frame'])) and F<=E and set(C)<=V
    assert e(h,g)in E and ({e(h,u)for u in V}|{e(g,u)for u in V-set(C)})<=E
    color(q['colouring10'],10,n,E)
    m=z['n'];P=[set(map(tuple,z[f'edges_part{j}']))for j in (1,2)];planarity(P,m)
    assert all(P0[j]<=P[j]for j in (0,1))
    M=z['quotient_map'];assert len(M)==m and M[:45]==M0 and set(M)==set(range(n))
    U=set.union(*P);assert {e(M[u],M[v])for u,v in U}==E;color(z['colouring9'],9,m,U)
    return (n,len(E)),m,list(map(len,P))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('files',type=Path,nargs='+');a=p.parse_args()
    for f in a.files:print(f.name,check(json.loads(f.read_text())))
