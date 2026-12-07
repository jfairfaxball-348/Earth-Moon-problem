"""Replay the two-terminal reductions; no planarity solver in the proof."""
from pathlib import Path
import json
import sys
import networkx as nx
from check_colour_construction import e,graph_of_donor

def normalize(z):
    if 'target'in z:return z['target']
    M=z['quotient_map'];E={e(M[u],M[v])for W in z['pages']for u,v in W};G=nx.Graph(sorted(E))
    T=[]
    for row in z['ladder']:
        U=set(row['donor']);H=G.subgraph(U);K={u for u,k in H.degree if k==10}
        D=dict(clique=sorted(K),cycle=sorted(e(u,v)for u,v in H.edges if {u,v}<=U-K))
        T.append(dict(row,donors=[dict(D,guard=u)for u in row['guards']]))
    return dict(n=len(z['ten']),edges=sorted(E),ladder=T,actual_crossings=z['cross'])

def main(f):
    q=normalize(json.loads(f.read_text()));E=set(map(tuple,q['edges']));X={e(*p)for p in q['actual_crossings']}
    F=E-X;P=[];T=q['ladder'];assert len(T)>=2
    for i,d in enumerate(T):
        A=set(d['covered']);Gs=set(d['guards']);S=set(Gs);D=set()
        for g,z in zip(d['guards'],d['donors'],strict=True):
            U,V=graph_of_donor(z);assert V<=F;D|=U
            K={u for u in A if e(u,g)not in F};S|=K
            assert all(all(e(u,w)in F or e(g,w)in F for w in U)for u in K)
        W=A|Gs|D;P.append(W);H={p for p in F if set(p)<=W}
        x,y=d['terminal']
        if i==0:
            H.add(e(x,y));U=W
            assert e(*T[1]['terminal'])==(e(x,y))
        else:
            if d['expanded_edge']:
                a,b=d['expanded_edge'];assert e(*T[i+1]['terminal'])==e(a,b)
                H.add(e(a,b))
            assert e(x,y)not in H and not {x,y}&S
            H={e(x if u==y else u,x if v==y else v)for u,v in H};U=W-{y}
        target=len(U);cap=6*target-12
        if len(H)>cap:
            print(f.name,'gate',i,target,len(H),'above Euler cap',cap);continue
        assert len(H)==cap-1
        G=nx.Graph(sorted(H));assert S<=U and set(G)==U and nx.is_forest(G.subgraph(S))
        assert sorted(map(len,nx.connected_components(G.subgraph(U-S))))==[6,11]
        print(f.name,'gate',i,target,len(H),'forest separator',sorted(S))
    for i,W in enumerate(P):
        for j,U in enumerate(P[:i]):
            assert U&W==(set(T[i]['terminal']) if i-j==1 else set())
    assert all(any(set(p)<=W for W in P)for p in F)
    print('Two-terminal induction checks passed; discarded crossings do not carry the colour argument.')

if __name__=='__main__':
    for f in map(Path,sys.argv[1:]):main(f)
