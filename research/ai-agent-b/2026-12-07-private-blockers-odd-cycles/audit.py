"""Check the private blocker and opposing-cycle proof, then replay the physical drawings."""
import argparse,json
from pathlib import Path
from audit_asymmetric_apex import H11,e,color,planarity
def check(w):
    q=w['target'];n=q['n'];h=q['hinge'];g=q['guard'];E=set(map(tuple,q['edges']));k=len(q['donors'])
    assert n==20*k+2 and e(h,g)in E
    F={e(h,g)};V={h,g}
    for j,(D,B,r,P)in enumerate(zip(q['donors'],q['bags'],q['pivots'],q['ports'],strict=True)):
        assert len(D)==len(B)==2 and set(B[0])=={r,*P} and len(P)==2 and len(B[0])==3
        for A,Z in zip(D,B,strict=True):
            A=set(map(tuple,A));T=H11(A,h)
            assert not (T-{h})&V and set(Z)<=T-{h} and Z
            V|=T;F|=A|{e(g,u)for u in T-set(Z)}
        F|={e(r,u)for u in B[1]}
        for W in q['source_module_pages'][j]:
            Q=[set(map(tuple,P0))for P0 in W];planarity(Q,n);assert set.union(*Q)<=E
    assert V==set(range(n))
    C0,C1=q['cycles'];assert C0[0]==C1[0]==0 and set(C0)&set(C1)=={0}and set(C0+C1)==set(range(k))
    A=[]
    for j,C in enumerate((C0,C1)):
        assert len(C)>=3 and len(C)%2==1 and len(C)==len(set(C))
        for i,u in enumerate(C):
            v=C[(i+1)%len(C)];b=(j+i)%2;A.append([u,v,b]);F.add(e(q['ports'][u][b],q['ports'][v][b]))
    assert A==q['arcs'] and F==E and len(E)==118*k+2
    color(q['colouring10'],10,n,E)
    m=w['n'];P=[set(map(tuple,w[f'edges_part{j}']))for j in (1,2)];planarity(P,m);F=set.union(*P);M=w['quotient_map']
    assert set(M)==set(range(n)) and len(M)==m and {e(M[u],M[v])for u,v in F}==E
    color(w['colouring9'],9,m,F)
    return n,len(E),m,list(map(len,P)),list(map(len,(C0,C1)))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('graphs',type=Path,nargs='+');a=p.parse_args()
    for f in a.graphs:print(f.name,check(json.loads(f.read_text())))
