"""Literal page and old-palette-blocking replay for the 26 constructed controls."""
import argparse,gzip,json
from pathlib import Path
import networkx as nx

def read(p):return json.loads(gzip.decompress(Path(p).read_bytes()) if p.endswith('.gz') else Path(p).read_text())
def main():
    p=argparse.ArgumentParser()
    for k in ('atlas','palette','alternate','controls'):p.add_argument(k)
    a=p.parse_args();A=read(a.atlas);p0=read(a.palette)['entries'][0]['palette'];T={u['id']:u['palette'] for u in read(a.alternate)}
    n=A['root']['n'];B=[{tuple(e) for e in A['root'][f'edges_part{j}']} for j in (1,2)];D=set()
    for Q in read(a.controls):
        i=Q['face_atlas_id'];w=tuple(Q['word']);c=T.get(i,p0);C=Q['colouring9'];G=[{tuple(e) for e in Q[f'edges_part{j}']} for j in (1,2)]
        assert (i,w) not in D;D.add((i,w))
        assert len(C)==Q['n']==n+3 and set(C)==set(range(9)) and not G[0]&G[1]
        E=set.union(*G);assert len(E)==217 and all(C[u]!=C[v] for u,v in E)
        P=[q.copy() for q in B]
        for b,e in A['rotations'][i]['moves']:
            e=tuple(e);P[b].remove(e);P[1-b].add(e)
        for j in (0,1):
            assert {e for e in G[j] if e[1]<n}==P[j]
            assert all(tuple(sorted((n+k,n+(k+1)%3))) in G[j] for k in range(3) if w[k]==j)
            X=nx.Graph();X.add_nodes_from(range(n+3));X.add_edges_from(G[j]);assert nx.check_planarity(X)[0]
        target=set(Q['target']);assert len(target)==7
        assert all({c[u] for u,v in E if u<n and v==x}==target for x in range(n,n+3))
    assert len(D)==26
    print('26 literal biplanar controls block the initial old palette and are properly nine-coloured')
if __name__=='__main__':main()
