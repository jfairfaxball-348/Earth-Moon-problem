"""Necessary lowest-degree forest filter for sparse K6-anchored critical factors."""
import argparse,collections,itertools as it,json
from pathlib import Path
import networkx as nx

def old_graph(w,h):
    G=nx.Graph();G.add_nodes_from(range(w))
    G.add_edges_from(e for j,e in enumerate(it.combinations(range(w),2)) if not (h>>j&1))
    return G

def forest(G):
    for S in nx.biconnected_components(G):
        if len(S)<3:continue
        H=G.subgraph(S);k=len(S);m=len(H.edges)
        if m==k*(k-1)//2:continue
        if k%2 and m==k and all(d==2 for _,d in H.degree):continue
        return False
    return True

def good_mask(w,h,m):
    G=old_graph(w,h);D=[u for u,d in G.degree if d>6]
    ex=2*len(G.edges)+(m-15-len(G.edges))-6*w
    if ex<0:return [],ex
    best=w-min(w,ex)
    Q=[u for u in G if u not in D]
    if len(Q)<best:return [],ex
    # If a lower-degree subgraph of the target exists, one of these
    # induced subsets of size *best* also exists by heredity.
    K=[]
    for S in it.combinations(Q,best):
        if forest(G.subgraph(S)):K.append(sum(1<<u for u in S))
    return K,ex

def main():
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('--out',type=Path,required=True);p.add_argument('--width',type=int,default=8);p.add_argument('--m',type=int,default=46);a=p.parse_args()
    R=[];Z=collections.defaultdict(lambda:[0,0])
    for i,L in enumerate(a.source.read_text().splitlines()):
        h=int(L);k=h.bit_count();W,ex=good_mask(a.width,h,a.m);Z[k][0]+=1
        if W and a.m-15-a.width*(a.width-1)//2+k>=6:
            Z[k][1]+=1;R.append(dict(source_index=i,body=h,k=k,max_high=ex,possible_low_masks=W))
    a.out.write_text(json.dumps(dict(stats=dict(Z),retained=R))+'\n')
    print(dict(Z),sum(x[1] for x in Z.values()),flush=True)
if __name__=='__main__':main()
