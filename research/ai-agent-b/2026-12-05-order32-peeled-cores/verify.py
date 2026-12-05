"""Verify explicit degree peeling, marked chromatic bounds and selected one-fill geometry."""
import argparse,gzip,itertools as it,json
from pathlib import Path
import networkx as nx
from layer_solver import run

def edge(u,v):return (u,v) if u<v else (v,u)

def monochromatic_checks(n,E,c):
    assert len(c)==n and all(isinstance(k,int) and 0<=k<10 for k in c)
    assert all(0<=u<v<n and c[u]!=c[v] for u,v in E)

def check_capacity(n,E,h):
    c=h['ten_certificate'];M=h['markers'];C=h['mark_capacities'];q=4
    monochromatic_checks(n,E,c)
    assert [2,2,3]==C and set(it.combinations(sorted(M),2))<=E
    N=[((1<<n)-1)^(1<<u) for u in range(n)]
    for u,v in E:N[u]^=1<<v;N[v]^=1<<u
    def found(B,k):
        if k==0:return True
        while B.bit_count()>=k:
            b=B&-B;B^=b
            if found(B&N[b.bit_length()-1],k-1):return True
        return False
    assert not found((1<<n)-1,q+1)
    assert all(not found(N[v],s) for v,s in zip(M,C))
    assert 9*q-sum(q-s for s in C)<n

def verify_peel(parent,h):
    E={tuple(x) for x in parent['edges']};c=parent['ten_certificate'];n=parent['n']
    monochromatic_checks(n,E,c)
    assert n==38 and h['n']==32 and len(E)==len(parent['edges'])
    G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(E)
    for v,W in h['deletion_steps']:
        assert W==sorted(G[v]) and len(W)<=8
        G.remove_node(v)
    V=h['source_labels'];assert V==sorted(G) and min(dict(G.degree()).values())>=9
    P={u:j for j,u in enumerate(V)}
    U={tuple(x) for x in h['edges']}
    assert U=={edge(P[u],P[v]) for u,v in G.edges()} and len(U)==len(h['edges'])
    assert h['ten_certificate']==[c[u] for u in V]
    check_capacity(32,U,h)

def scopes(n,E,H):
    P=H['generators'];A=set(it.combinations(range(n),2))
    for p in P:
        assert sorted(p)==list(range(n))
        assert {edge(p[u],p[v]) for u,v in E}==E
    R=[]
    for p,w in zip(H['reps'],H['sizes']):
        x=tuple(p);assert x in A
        W={x};Q=[x]
        for u,v in Q:
            for f in P:
               y=edge(f[u],f[v])
               if y not in W:W.add(y);Q.append(y)
        assert len(W)==w and W<=A
        R.append(x);A-=W
    assert not A and len(R)==len(H['reps'])==len(H['sizes'])
    return R

def main():
    p=argparse.ArgumentParser();p.add_argument('--geometry',action='store_true')
    p.add_argument('--seconds',type=float,default=15);p.add_argument('--only',type=int);a=p.parse_args()
    r=Path(__file__).resolve().parent
    U=json.loads(gzip.decompress((r/'evidence.json.gz').read_bytes()))
    for x in U['cores']:
        j=x['id']
        if a.only is not None and j!=a.only:continue
        H=x['core'];n=H['n'];E={tuple(q) for q in H['edges']}
        verify_peel(x['parent'],H)
        if 'closed_one_fill' not in x:
            print(j,'exact ten and verified degree-eight peel; no geometry closure in this archive')
            continue
        assert len(E)==6*n-13
        A=scopes(n,E,x['closed_one_fill'])
        print(j,'exact ten and complete one-fill orbit cover:',len(A))
        if a.geometry:
            for i,e in enumerate(A):
                z,*_=run(n,E,((),(e,)),a.seconds,'g4','seqcounter',star=True,lex=True)
                if z!='UNSAT':raise SystemExit(f'case {j}:{i} returned {z}; not verified')
            print(j,'VERIFIED: no biplanar split',flush=True)
if __name__=='__main__':main()
