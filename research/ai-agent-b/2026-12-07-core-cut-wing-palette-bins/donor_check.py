"""Independently replay the shared-wing donor, its sparse frame and the palette claim."""
import argparse,itertools as it,json
from pathlib import Path
from audit_asymmetric_apex import e,clique,planarity,color,H11

def donor(A):
    h=A['apex'];u,v=A['ends'];Q=[set(map(tuple,W))for W in A['pages']];U=set.union(*Q)
    n=A['n'];assert (n,len(U))==(20,98) and e(u,v)not in U
    planarity(Q,n);color(A['nine'],9,n,U)
    W=set(map(tuple,A['wing']));T=set(map(tuple,A['fresh']))
    assert W|T==U and W&T<={e(h,u),e(h,v)}
    E0=W|{e(u,v)}
    H=H11(E0,h)
    assert all(e(x,t)in E0 for x in (u,v)for t in H if x!=t)
    J=H11({e(u if x==v else x,u if y==v else y)for x,y in T},h)
    assert H&J=={u,h} and all(e(h,x)in U for x in range(20)if x!=h)
    assert h not in (u,v)
    F={f for f in W if h not in f}
    # Under seven hues outside h the wing's ends are equal; identifying
    # the fresh endpoints gives the second K5+C5 body, impossible.
    return U,Q,H,F

def probe(z):
    q=z['target'];E=set(map(tuple,q['edges']));M=z['quotient_map'];n=q['n'];g=q['guard'];h=q['apex']
    U,Q,W,F=donor(q['actual_core_cut_A']);B=set(q['bag']);c=q['center']
    assert B and B<=set(range(20))-W and h==q['actual_core_cut_A']['apex']
    assert W=={x for f in q['whole_shared_wing']for x in f}
    z0=20;x,y=q['actual_core_cut_A']['ends']
    for j,T in enumerate(q['trace']):
        f=tuple(T['missing']);J=set(T['fresh']);S=set(T['first'])
        assert S and S<J and J==set(range(z0,z0+7))
        if not j:assert f==e(x,y)and f not in F
        else:F.remove(f)
        u,v=f
        F|=clique(J)|{e(u,x0)for x0 in S}|{e(v,x0)for x0 in J-S}
        z0+=7
    assert z0==g==n-1 and c in range(20,g)
    V=set(range(20,g));X=set(map(tuple,q['crossings']))
    E0=U|F|{e(h,u)for u in V|{g}}|{e(g,u)for u in (set(range(20))-{h}-B)|(V-{c})}|{e(c,u)for u in B}
    assert not X&E0 and X|E0==E and all(u in set(range(20))-W and v in V for u,v in X)
    color(q['colouring10'],10,n,E)
    Z=[set(map(tuple,z[f'edges_part{j}']))for j in (1,2)]
    planarity(Z,z['n']);color(z['colouring9'],9,z['n'],set.union(*Z))
    assert M[:20]==list(range(20)) and all(Q[j]<=Z[j]for j in (0,1)) and set(M)==set(range(n))
    assert {e(M[u],M[v])for W in Z for u,v in W}==E
    return(n,len(E)),(z['n'],list(map(len,Z))),len(q['trace']),len(B)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('files',type=Path,nargs='+');p.add_argument('--donors-only',action='store_true');a=p.parse_args()
    for f in a.files:
        z=json.loads(f.read_text())
        if a.donors_only:
            E,P,W,R=donor(z);print(f.name,len(E),list(map(len,P)),sorted(W))
        else:print(f.name,*probe(z))
