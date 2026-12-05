"""Check the named two-edge replacements and a simple ten-colour certificate."""
import argparse,gzip,itertools as it,json
from pathlib import Path
import networkx as nx
def load(p):return json.loads(gzip.decompress(Path(p).read_bytes()))
def main():
 p=argparse.ArgumentParser();p.add_argument('archive');a=p.parse_args()
 base=load(Path(__file__).resolve().parent.parent/'2026-12-05-edge-exchanges'/'single_exchange_evidence.json.gz')
 W={z['lead']:z for z in base};seen=[]
 for h in load(a.archive):
    n=h['n'];E={tuple(e) for e in h['edges']};V=set(range(n))
    assert n==26 and len(E)==142
    Z=W[h['source']];U={tuple(e) for e in Z['edges']};R=set(map(tuple,h['removed']));A=set(map(tuple,h['added']))
    assert Z['n']==n and len(R)==len(A)==2 and R<=U and not A&U and E==(U-R)|A
    c=h['ten_certificate'];assert len(c)==n and all(0<=x<10 for x in c) and all(c[u]!=c[v] for u,v in E)
    assert not any(all(e not in E for e in it.combinations(q,2)) for q in it.combinations(sorted(V),4))
    u,v=h['small_roots'];assert u<v and (u,v) in E
    for w in (u,v):
       L={x for x in V if x!=w and tuple(sorted((w,x))) not in E}
       assert all(e in E for e in it.combinations(sorted(L),2))
    G=nx.Graph();G.add_nodes_from(V);G.add_edges_from(E)
    assert not any(nx.is_isomorphic(G,H) for H in seen)
    seen.append(G)
    # Two distinct classes are needed for the adjacent roots and
    # each holds at most two vertices. Seven other classes of size
    # at most three only reach 2*2+7*3=25 vertices.
    print(f'VERIFIED {h["id"]}: exact ten colours, two-edge replacement')
 assert len(seen)==5
if __name__=='__main__':main()
