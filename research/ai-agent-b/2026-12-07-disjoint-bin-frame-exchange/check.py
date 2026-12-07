"""Replay a sparse frame drinking two guard-hue bins from Agent A's literal chain."""
import argparse,itertools as it,json
from pathlib import Path
from audit_asymmetric_apex import H11,clique,color,e,planarity

def probe(z):
    q=z['target'];a=q['chain'];nA=a['n'];h=a['apex'];g=a['guard'];L=q['label_map'];E=set(map(tuple,q['edges']));N=q['n']
    P=[set(map(tuple,W))for W in a['pages']];U=set.union(*P)
    assert nA==75 and len(U)==416 and L[:nA]==list(range(nA))
    planarity(P,nA);color(a['nine'],9,nA,U)
    B=[]
    for J in q['bins']:
        V=H11(set(map(tuple,J['donor_edges'])),h)
        assert set(map(tuple,J['donor_edges']))<=U and set(J['private'])|set(J['anchors'])==V
        assert all(e(u,g)in U for u in J['anchors'])
        A={u for u in J['private']if e(g,u)not in U};assert A==set(J['bag']) and A
        B.append(A)
    assert len(B)==2 and not B[0]&B[1]
    F=clique(range(nA,nA+8));k=nA+8
    for J in q['trace']:
        u,v=J['removed'];B0=set(J['fresh']);I=set(J['first'])
        assert B0==set(range(k,k+7))and I and I<B0
        F.remove(e(u,v));F|=clique(B0)|{e(u,w)for w in I}|{e(v,w)for w in B0-I};k+=7
    assert F==set(map(tuple,q['frame']))and len(L)==k and len(set(L[nA:]))==k-nA
    S=set(range(nA,k));A=q['centres'];assert len(A)==len(set(A))==2 and set(A)<=S
    D=U|F|{e(h,u)for u in S}|{e(g,u)for u in S-set(A)}|{e(u,w)for u,B0 in zip(A,B,strict=True)for w in B0}
    assert {e(L[u],L[v])for u,v in D}==E and set(L)==set(range(N))
    color(q['colouring10'],10,N,E)
    Q=[set(map(tuple,z[f'edges_part{j}']))for j in (1,2)];planarity(Q,z['n']);color(z['colouring9'],9,z['n'],set.union(*Q))
    M=z['quotient_map'];assert M[:nA]==list(range(nA)) and len(M)==z['n'] and all(P[j]<=Q[j]for j in (0,1))
    assert {e(M[u],M[v])for W in Q for u,v in W}==E
    if 'literal_prefix' in q:
        assert M[:len(q['literal_prefix'])]==q['literal_prefix']
        assert all(set(map(tuple,W))<=Q[j]for j,W in enumerate(q['literal_seed']))
    return(N,len(E)),(z['n'],list(map(len,Q))),list(map(len,B)),q['identification'],q['actual_shared']

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('files',type=Path,nargs='+');a=p.parse_args()
    for f in a.files:print(f.name,*probe(json.loads(f.read_text())))
