"""Independently replay the two-spare pigeonhole construction."""
import argparse,itertools as it,json
from pathlib import Path
from audit_asymmetric_apex import H11,e,color,planarity
def clique(A):
    return {e(u,v)for u,v in it.combinations(sorted(A),2)}
def block(D,h,g,P,T):
    V=H11(D,h);a,b=T
    assert {a,b}<=V-{h} and g not in V
    R=D-{e(h,a),e(h,b)}|{e(g,u)for u in V-{a,b}}
    assert set.union(*P)==R and len(R)==57
    return V,R
def verify(x):
    q=x.get('target')
    if q is None:
        n=x['n'];P=[set(map(tuple,x[f'edges_part{j}']))for j in (1,2)];planarity(P,n)
        V,E=block(set(map(tuple,x['donor_edges'])),0,1,P,x['ports'])
        return 'literal block',n,len(E),list(map(len,P))
    n=q['n'];h=q['hinge'];g=q['guard'];s=len(q['groups']);k=len(q['donors'])
    assert k==2*s+1 and n==10*k+2
    E=set(map(tuple,q['edges']));R={e(h,g)};U={h,g}
    for D,TT,P in zip(q['donors'],q['ports'],q['source_module_pages'],strict=True):
        P=[set(map(tuple,W))for W in P];planarity(P,n)
        V,W=block(set(map(tuple,D)),h,g,P,TT)
        assert not (V-{h})&U;U|=V;R|=W
    assert U==set(range(n))
    assert sorted(u for W in q['groups']for u in W)==sorted(u for W in q['ports']for u in W)
    for G in q['groups']:
        G=set(G);assert all(len(G&set(W))<=1 for W in q['ports']);R|=clique(G)
    assert R==E;color(q['colouring10'],10,n,E)
    m=x['n'];P=[set(map(tuple,x[f'edges_part{j}']))for j in (1,2)];planarity(P,m);M=x['quotient_map']
    assert len(M)==m and set(M)==set(range(n))
    W=set.union(*P);assert {e(M[a],M[b])for a,b in W}==E;color(x['colouring9'],9,m,W)
    return 'exact-ten image and proper-nine literal lift',n,len(E),m,list(map(len,P))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('files',nargs='+',type=Path);a=p.parse_args()
    for f in a.files:print(f.name,verify(json.loads(f.read_text())))
