from collections import Counter,defaultdict
from itertools import combinations,combinations_with_replacement,product
import json,networkx as nx
from minimal14 import *
from census13 import matching
D=Path(__file__).parent

def main():
    V=set(range(13));base=json.loads((D/'reduced-14.json').read_text());reps=defaultdict(list);M=[]
    def offer(F,S):
        if len(F)<17 or matching(V,F)!=4:return
        U=independent8(F,V)
        if any(not pairs(A)&F for A in combinations(sorted(V),9)):return
        P=set.intersection(*U) if U else V
        for p,q in combinations(sorted(P),2):
            if (p,q)in F:continue
            g=nx.Graph();g.add_nodes_from(V);g.add_edges_from(F);nx.set_node_attributes(g,{v:str(int(v in (p,q)))for v in V},'a')
            key=(len(F),nx.weisfeiler_lehman_graph_hash(g,node_attr='a'))
            if any(nx.is_isomorphic(g,h,node_match=lambda a,b:a['a']==b['a'])for h in reps[key]):continue
            reps[key].append(g);M.append(certificate(F,S,13,p,q))
    for d in base:offer(pairs(range(13))-{tuple(e)for e in d['edges']},set())
    for g in nx.graph_atlas_g():
        if len(g)!=7 or not nx.is_connected(g) or nx.is_bipartite(g) or any(nx.triangles(g).values()) or len(g.edges)<9:continue
        C={edge(*z)for z in g.edges}
        if any(not pairs(A)&C for A in combinations(range(7),4)):continue
        for subset in [A for i in range(4) for A in combinations(range(7),i)if not pairs(A)&C]:
            for j in range(6):
                if len(subset)+j>8:continue
                offer(C|{edge(12,u)for u in {*subset,*range(7,7+j)}},{12})
    C={edge(i,(i+1)%5)for i in range(5)}
    A=[set(A)for i in range(3)for A in combinations(range(5),i)if not pairs(A)&C]
    for B1,B2 in product(A,repeat=2):
        for M0 in combinations_with_replacement(range(4),6):
            N1=B1|{u for u,m in enumerate(M0,5)if m&1}
            N2=B2|{u for u,m in enumerate(M0,5)if m&2}
            if max(len(N1),len(N2))>8:continue
            F=C|{edge(u,11)for u in N1}|{edge(u,12)for u in N2}
            offer(F,{11,12})
            if not N1&N2:offer(F|{(11,12)},{11,12})
    M.sort(key=lambda d:(len(d['edges']),d['edges'],d['anchors']))
    (D/'census-14.json').write_text(json.dumps(M,separators=(',',':'))+'\n')
    print('total rooted order-14',len(M),'edge counts',dict(Counter(len(d['edges'])for d in M)),flush=True)
if __name__=='__main__':main()
