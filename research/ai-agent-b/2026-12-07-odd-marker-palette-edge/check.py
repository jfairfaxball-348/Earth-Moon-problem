"""Independent structural and literal replay for odd marker cycles."""
import argparse,itertools as it,json
from pathlib import Path
import networkx as nx

def e(u,v):
    assert u!=v
    return tuple(sorted((u,v)))

def colour(C,k,n,E):
    assert len(C)==n and set(C)<=set(range(k)) and all(C[u]!=C[v]for u,v in E)

def check(z,K):
    n=z['n'];P=[set(map(tuple,z[f'edges_part{i}']))for i in (1,2)];E=set.union(*P)
    assert not P[0]&P[1]
    for W in P:
        assert all(0<=u<v<n for u,v in W)
        G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(sorted(W))
        b,R=nx.check_planarity(G);assert b;R.check_structure()
    colour(z['colouring9'],9,n,E)
    q=z['target'];U=set(map(tuple,q['edges']));M=z['quotient_map']
    assert set(M)==set(range(q['n'])) and len(M)==n and U=={e(M[u],M[v])for u,v in E}
    p,r=q['palette_edge'];B={p,r};seen=set(B);logical=set()
    D=[]
    for x in q['donors']:
        F=set(K);nn=11
        for T in x['donor_join_trace']:
            u,v=T['old_removed'];a,b=T['donor_removed'];I=T['right_map'];h=T['anchor']
            assert e(u,v)in F and e(a,b)in K
            assert len(I)==len(set(I))==11 and set(I)-{h}==set(range(nn,nn+10))
            assert h in (u,v) and h in (I[a],I[b])
            y=next(s for s in (u,v)if s!=h);x0=next(t for t in (a,b)if I[t]!=h)
            assert tuple(T['added'])==e(y,I[x0])
            F.remove(e(u,v));F|={e(I[a0],I[b0])for a0,b0 in K-{e(a,b)}}|{e(y,I[x0])};nn+=10
        J=x['donor_map'];g=x['marker'];assert len(J)==len(set(J))==nn and set(J)&seen==B and g not in set(J)|seen
        A=set(J)-B;assert set(x['visible'])==A
        logical|={e(J[u],J[v])for u,v in F}|{e(g,u)for u in A}
        assert (min(B),max(B))in logical
        seen|=set(J)|{g};D.append(g)
    from collections import Counter
    scales=Counter(M)
    assert set(u for u,d in scales.items()if d!=1)<=set(D)
    assert all({u for u in J['donor_map']}<=set(u for u,d in scales.items()if d==1)for J in q['donors'])
    assert D==q['markers']and len(D)>=3 and len(D)%2==1 and seen==set(range(q['n']))
    logical|={e(u,v)for u,v in zip(D,D[1:]+D[:1])}
    assert logical==U
    colour(q['colouring10'],10,q['n'],U)
    # By the Hajós argument each donor demands nine colours.
    # A marker understands all hues except possibly the two anchor hues.
    return(q['n'],len(U)),(n,list(map(len,P))),len(D)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('control',type=Path);p.add_argument('targets',type=Path,nargs='+');a=p.parse_args()
    z=json.loads(a.control.read_text());K={e(u,v)for j in(1,2)for u,v in z[f'edges_part{j}']}
    # The known Sulanke form is independently recovered from the exact edge set.
    G=nx.Graph(K);C={u for u,k in G.degree if k==10};R=set(G)-C
    assert len(C)==6 and len(R)==5 and nx.is_connected(G.subgraph(R))and all(G.subgraph(R).degree(u)==2 for u in R)
    for f in a.targets:print(f.name,*check(json.loads(f.read_text()),K))
