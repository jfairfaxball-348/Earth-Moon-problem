"""All-size quotient peeling, with degree-list (non-Gallai block) absorption."""
import argparse,json,time,collections,networkx as nx
from bootstrap_repair import load, matchings, partitions
def qgraph(G,groups):
    mp={v:g[0] for g in groups for v in g}
    Q=nx.Graph();Q.add_nodes_from(mp.get(u,u) for u in G)
    Q.add_edges_from((mp.get(u,u),mp.get(v,v)) for u,v in G.edges)
    assert not nx.number_of_selfloops(Q)
    return Q
def badblocks(Q,k=11,pinned=()):
    low=Q.subgraph([v for v in Q if Q.degree(v)==k and v not in pinned])
    for b in nx.biconnected_components(low):
        n=len(b)
        if n<4:continue # K2, K3 always Gallai
        J=low.subgraph(b);m=J.number_of_edges()
        if m==n*(n-1)//2:continue # clique
        if n%2 and m==n and all(d==2 for _,d in J.degree()):continue # odd cycle
        yield sorted(b)
def peel(Q,k=11,pinned=()):
    steps=[]
    while Q:
        q=[v for v in Q if Q.degree(v)<k and v not in pinned]
        if q:
            for v in q:
                assert Q.degree(v)<k;steps.append(('greedy',[v]));Q.remove_node(v)
            continue
        B=next(badblocks(Q,k,pinned),None)
        if B is not None:
            steps.append(('degree-list',B));Q.remove_nodes_from(B)
        else:break
    return Q,steps
def run(A,B,x,mode,pin=True):
    G=nx.compose(A,B);ns=sorted(G[x]);total=0;best=None;watch=collections.Counter()
    for groups in (((u,v),) for i,u in enumerate(ns) for v in ns[i+1:] if not G.has_edge(u,v)) if mode=='single' else (matchings(ns,G) if mode=='pairs' else partitions(ns,G)):
        total+=1;Q=qgraph(G,groups);Q,steps=peel(Q,pinned={g[0] for g in groups} if pin else ())
        watch[len(Q)]+=1
        data={'groups':groups,'core':len(Q),'blocks':sum(s[0]=='degree-list' for s in steps),'steps':steps}
        if best is None or len(Q)<best['core']:best=data
        if len(Q)<=11:break
    return {'root':x,'mode':mode,'pin':pin,'trials':total,'core_sizes':dict(watch),'best':best}
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('graph');ap.add_argument('--root',type=int);ap.add_argument('--mode',choices=['single','pairs','partitions'],default='single');ap.add_argument('--unpin',action='store_true');a=ap.parse_args()
    A,B=load(a.graph);G=nx.compose(A,B)
    roots=[a.root] if a.root is not None else [v for v in G if G.degree(v)==11]
    for v in roots:print(json.dumps(run(A,B,v,a.mode,not a.unpin),separators=(',',':')),flush=True)
