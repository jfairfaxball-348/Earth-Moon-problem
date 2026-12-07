"""Verify the colour argument and all three literal slice embeddings."""
import argparse,itertools as it,json
from pathlib import Path
from audit_asymmetric_apex import H11,e,color,planarity
def clique(A):return {e(u,v)for u,v in it.combinations(sorted(A),2)}
def check(x):
    q=x['target'];n=q['n'];m=x['n'];h=q['apex'];g=q['guard'];E=set(map(tuple,q['edges']));C=set(q['centres'])
    P=[set(map(tuple,x[f'edges_part{j}']))for j in (1,2)];planarity(P,m);M=x['quotient_map']
    B=set.union(*P);assert len(M)==m and set(M)==set(range(n)) and {e(M[u],M[v])for u,v in B}==E
    color(x['colouring9'],9,m,B);color(q['colouring10'],10,n,E)
    R=set()
    for S,L in zip(q['actual_slices'],x['literal_slice_embeddings'],strict=True):
        L={int(u):v for u,v in L.items()}
        assert len(L)==len(set(L.values())) and all(M[a]==u for u,a in L.items())
        for j,W in enumerate(S):
            assert {e(L[u],L[v])for u,v in W}<=P[j];R|={tuple(f)for f in W}
    for D,U in zip(q['donors'],[q['dual_centres'],[q['tail_centre']]],strict=True):
        D=set(map(tuple,D));V=H11(D,h);assert D<=R and all(e(g,v)in R or e(u,v)in R for u in U for v in V)
    F=set(map(tuple,q['initial']));V={u for f in F for u in f}
    assert len(V)==10 and H11(F|{e(h,u)for u in V},h)==V|{h}
    for (a,b),W,S in q['trace']:
        W=set(W);S=set(S);assert len(W)==7 and S and S<W and not W&V
        F.remove(e(a,b));F|=clique(W)|{e(a,x)for x in S}|{e(b,x)for x in W-S};V|=W
    assert e(h,g)in E and C<=V and F==set(map(tuple,q['frame'])) and F<=E
    assert {e(h,u)for u in V}|{e(g,u)for u in V-C}<=E
    return n,len(E),m,[len(W)for W in P],len(q['donors'])
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('files',type=Path,nargs='+');a=p.parse_args()
    for f in a.files:print(f.name,check(json.loads(f.read_text())))
