"""Complete rooted isomorphism census at n=13 using Tutte–Berge + graph atlas."""
from collections import Counter
from itertools import combinations,product
import sys,json
from pathlib import Path
import networkx as nx
sys.path.insert(0,str(Path(__file__).parents[1]))
from replay import matching,edge,pairs,component,graph,word
D=Path(__file__).parent

def independent8(F,V):
    return [set(s)for s in combinations(sorted(V),8)if not pairs(s)&F]

def certificate(F,S,x,p,q):
    n=x+1;V=set(range(x));T=V-S
    cc=[];U=set(T)
    while U:
        A=component(F,U,min(U));U-=A;cc.append(sorted(A))
    assert sum(len(a)%2 for a in cc)==n-1-2*(n-10)+len(S)
    FM=nx.Graph();FM.add_nodes_from(V);FM.add_edges_from(F)
    M=sorted(edge(*z)for z in nx.max_weight_matching(FM,maxcardinality=True))
    E=pairs(range(n))-F-{edge(x,p),edge(x,q)};W=[]
    for a in (p,q):
        G=FM.copy();G.remove_node(a)
        A=nx.max_weight_matching(G,maxcardinality=True)
        if len(A)!=n-10:continue
        C=[(x,a),*A];U={u for L in C for u in L}
        C.extend((v,)for v in set(range(n))-U)
        w=[-1]*n
        for i,L in enumerate(C):
            for v in L:w[v]=i
        word(w,E,n,9);W.append(w)
    d=dict(n=n,edges=sorted(E),center=x,anchors=[p,q],geometry='UNRESOLVED',status='CONTROL' if W else 'OPEN',matching=M,tutte_barrier=sorted(S),tutte_components=cc,words=W)
    if W:d['word9']=W[0]
    return d

def census():
    C5={edge(i,(i+1)%5)for i in range(5)};V=set(range(12));pool=[]
    for g in nx.graph_atlas_g():
        if g.number_of_nodes()!=7 or not nx.is_connected(g) or nx.is_bipartite(g) or any(nx.triangles(g).values()):continue
        pool.append((set(map(lambda z:edge(*z),g.edges())),set()))
    pool.extend([(C5|{(5,6),(6,7)},set()),(C5|{(5,6)},set())])
    for touch in [set(),{0},{0,2}]:
        for r in range(7):
            for U in combinations(range(5,11),r):
                pool.append((C5|{edge(11,u) for u in touch|set(U)},{11}))
    reps=[];loose=0
    for F,S in pool:
        if matching(V,F)!=3 or len(F)<10:continue # 66+10-66=10
        U=independent8(F,V)
        P=set.intersection(*U) if U else V
        for p,q in combinations(sorted(P),2):
            if edge(p,q) in F:continue
            loose+=1
            G=nx.Graph();G.add_nodes_from(V);G.add_edges_from(F)
            nx.set_node_attributes(G,{u:int(u in (p,q))for u in V},'anchor')
            if any(nx.is_isomorphic(G,H,node_match=lambda a,b:a['anchor']==b['anchor']) for H,_ in reps):continue
            reps.append((G,certificate(F,S,12,p,q)))
    print('rooted classes',len(reps),'labelled candidates before dedup',loose,'edge counts',dict(Counter(len(d['edges'])for _,d in reps)))
    return sorted((d for _,d in reps),key=lambda d:(len(d['edges']),d['edges'],d['anchors']))

if __name__=='__main__':
    R=census()
    for i,d in enumerate(R):
        (D/f'switch-no-spoke-13-{i:02d}.json').write_text(json.dumps(d,separators=(',',':'))+'\n')
    (D/'census-13.json').write_text(json.dumps(R,separators=(',',':'))+'\n')
