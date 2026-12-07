"""Replay a shared-wing frame with two separate guard-hue bins."""
import argparse,itertools as it,json
from pathlib import Path
from audit_asymmetric_apex import H11,clique,color,e,planarity
from audit_shared_wing_asymmetric import donor

def probe(z):
    q=z['target'];c=q['actual_chain'];nA=c['n'];h=c['apex'];g=c['guard'];M=q['core_map'];n=q['n']
    U0=[set(map(tuple,W))for W in c['pages']];U=set.union(*U0)
    assert (nA,len(U))==(75,416)and h==q['apex']and g==q['guard'];planarity(U0,nA);color(c['nine'],9,nA,U)
    B=[]
    for b in q['bins']:
        D=set(map(tuple,b['edges']));V=H11(D,h)
        assert D<=U and V==set(b['private'])|set(b['anchors'])and all(e(g,u)in U for u in b['anchors'])
        S={u for u in b['private']if e(g,u)not in U}
        assert S==set(b['bag'])and S;B.append(S)
    assert len(B)==2 and not B[0]&B[1]
    core=q['actual_core_cut'];U1,P,V,_=donor(core);h0=core['apex'];x,y=core['ends']
    assert len(M)==len(set(M))==20 and M[h0]==h and set(M)-{h}==set(range(nA,nA+19))
    flip=q['core_flip'];Q=[U0[j]|{e(M[u],M[v])for u,v in P[j^flip]}for j in (0,1)]
    assert Q==[set(map(tuple,W))for W in q['literal_seed']]
    E0=set.union(*Q);assert len(E0)==514
    F={e(M[u],M[v])for u,v in core['wing']if h0 not in (u,v)};W={M[u]for u in V}-{h};assert W==set(q['shared_wing'])
    k=nA+19
    for j,t in enumerate(q['trace']):
        u,v=t['missing'];S=set(t['first']);D=set(t['fresh'])
        assert S and S<D and D==set(range(k,k+7))
        if not j:assert e(u,v)==e(M[x],M[y])and e(u,v)not in F
        else:F.remove(e(u,v))
        F|=clique(D)|{e(u,w)for w in S}|{e(v,w)for w in D-S}
        k+=7
    assert k==n
    A=q['centres'];J=W|set(range(nA+19,n))
    assert len(A)==2 and A[0]in W and A[1]in range(nA+19,n)
    E=set(map(tuple,q['edges']))
    assert E==E0|F|{e(h,u)for u in range(nA+19,n)}|{e(g,u)for u in J-set(A)}|{e(u,v)for u,B0 in zip(A,B,strict=True)for v in B0}
    color(q['colouring10'],10,n,E)
    W=[set(map(tuple,z[f'edges_part{j}']))for j in (1,2)];planarity(W,z['n']);color(z['colouring9'],9,z['n'],set.union(*W));L=z['quotient_map']
    assert q['literal_prefix']==list(range(nA+19))and L[:nA+19]==q['literal_prefix'] and all(Q[j]<=W[j]for j in (0,1))
    assert set(L)==set(range(n))and {e(L[u],L[v])for R in W for u,v in R}==E
    return(n,len(E)),(z['n'],list(map(len,W))),list(map(len,B)),len(q['trace'])

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('files',type=Path,nargs='+');a=p.parse_args()
    for f in a.files:print(f.name,*probe(json.loads(f.read_text())))
