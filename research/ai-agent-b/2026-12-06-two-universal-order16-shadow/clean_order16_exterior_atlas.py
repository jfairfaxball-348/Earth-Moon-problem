"""Complete unlabeled complements on w=7 or 8 exterior vertices under an edge cap."""
import argparse,itertools as it, collections
import networkx as nx
from pathlib import Path

def g6(G):
    return nx.to_graph6_bytes(G,header=False).strip()

def atlas(n,cap):
    w=n if n<=7 else n-1
    G=[q for q in nx.graph_atlas_g() if len(q)==w and len(q.edges)<=cap]
    if n<=7:return G
    M=collections.defaultdict(list);R=[]
    for q in G:
        m=cap-len(q.edges)
        for s in range(min(w,m)+1):
            for T in it.combinations(range(w),s):
                b=q.copy();b.add_node(w);b.add_edges_from((v,w) for v in T)
                j=(len(b.edges),nx.weisfeiler_lehman_graph_hash(b))
                if any(nx.is_isomorphic(b,t) for t in M[j]):continue
                M[j].append(b);R.append(b)
    return R

def main():
 p=argparse.ArgumentParser();p.add_argument('--n',type=int,choices=[7,8],required=True);p.add_argument('--cap',type=int,required=True);p.add_argument('--out',type=Path,required=True)
 a=p.parse_args();G=sorted(atlas(a.n,a.cap),key=lambda q:(len(q.edges),g6(q)))
 a.out.write_text('\n'.join(str(sum(1<<i for i,e in enumerate(it.combinations(range(a.n),2)) if q.has_edge(*e))) for q in G)+'\n')
 print(dict(sorted(collections.Counter(len(q.edges) for q in G).items())))
if __name__=='__main__':main()
