"""All order-14 matching switches not reducible by a nonanchor barrier deletion."""
import itertools as I,json
from pathlib import Path
import networkx as nx
from census13 import certificate, independent8, edge,pairs
D=Path(__file__).parent

def canon_layers(limit,target,cap):
    states=[]
    for G in nx.graph_atlas_g():
        if len(G)!=7 or G.number_of_edges()<target-cap*(limit-7):continue
        if max(dict(G.degree).values())>cap or any(nx.triangles(G).values()):continue
        states.append(G)
    for n in range(8,limit+1):
        pool={}
        for G in states:
            V=sorted(G);U=[v for v in V if G.degree(v)<cap]
            for j in range(max(0,target-cap*(limit-n)-G.number_of_edges()),min(cap,len(U))+1):
                for T in I.combinations(U,j):
                    if any(G.has_edge(*z)for z in I.combinations(T,2)):continue
                    H=G.copy();H.add_node(n-1);H.add_edges_from((u,n-1)for u in T)
                    key=nx.weisfeiler_lehman_graph_hash(H)
                    A=pool.setdefault(key,[])
                    if not any(nx.is_isomorphic(H,J)for J in A):A.append(H)
        states=[H for A in pool.values() for H in A]
        print('unrooted prefix count',n,len(states),flush=True)
    return states

def run(n):
    # Justified separately by the edge budget / barrier argument for n=14,15.
    assert n in (14,15)
    k=n-10;N=n-1;c=2*k+1;o=N-c;V=range(N);threshold=len(pairs(V))+n-3-(6*n-12)
    reps=[]
    for G in canon_layers(c,threshold,k):
        if not nx.is_connected(G)or nx.is_bipartite(G):continue
        F={edge(*t)for t in G.edges};U=independent8(F,V)
        if any(not pairs(j)&F for j in I.combinations(V,9)):continue
        anchors=set.intersection(*U)if U else set(V)
        for p,q in I.combinations(sorted(anchors),2):
            if (p,q)in F:continue
            H=G.copy();H.add_nodes_from(V);nx.set_node_attributes(H,{u:int(u in (p,q))for u in V},'a')
            if any(nx.is_isomorphic(H,e,node_match=lambda a,b:a['a']==b['a'])for e,_ in reps):continue
            if len(nx.max_weight_matching(H,maxcardinality=True))!=k:continue
            reps.append((H,certificate(F,set(),n-1,p,q)))
    data=sorted((d for _,d in reps),key=lambda d:(len(d['edges']),d['edges'],d['anchors']))
    (D/f'reduced-{n}.json').write_text(json.dumps(data,separators=(',',':'))+'\n')
    for i,d in enumerate(data):(D/f'reduced-{n}-{i:02d}.json').write_text(json.dumps(d,separators=(',',':'))+'\n')
    print('barrier-free rooted classes',n,len(data),flush=True)
if __name__=='__main__':
    import sys
    run(int(sys.argv[1]))
