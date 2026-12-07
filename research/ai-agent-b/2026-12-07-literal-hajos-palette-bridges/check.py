"""Replay the labelled two-page graphs, Hajós seams and active contacts."""
from pathlib import Path
import itertools as it
import json
import networkx as nx

P=Path(__file__).resolve().parent
S=json.loads((P/'sources.json').read_text())

def e(u,v):
    assert u!=v
    return tuple(sorted((u,v)))

def check_pages(n, pages):
    assert not pages[0]&pages[1]
    for W in pages:
        assert all(0<=u<v<n for u,v in W)
        G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(sorted(W))
        ok,R=nx.check_planarity(G);assert ok;R.check_structure()

def has_donor(n,E):
    G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(sorted(E))
    Q={v for W in nx.find_cliques(G) for v in it.combinations(sorted(W),6)}
    for W in Q:
        X=set.intersection(*(set(G[u])for u in W))
        for V in it.combinations(sorted(X),5):
            H=G.subgraph(V)
            if H.number_of_edges()==5 and set(dict(H.degree).values())=={2} and nx.is_connected(H):return True
    return False

def glue(q):
    if isinstance(q,str):
        z=S[q];V=[set(map(tuple,W))for W in z['pages']];n=z['n']
        check_pages(n,V);assert has_donor(n,set.union(*V))
        return z['n'],V
    n,V=glue(q['left']);m,W=glue(q['right'])
    j=q['page'];a,b=q['identified'];c,d=tuple(q['removed_left']),tuple(q['removed_right']);k=0 if d in W[0] else 1
    assert a in c and b in d and c in V[j] and d in W[k]
    M=q['right_map'];assert len(M)==m and len(set(M))==m and M[b]==a and set(M)-{a}==set(range(n,n+m-1))
    V[j].remove(c);W[k].remove(d)
    H=e(next(v for v in c if v!=a),M[next(v for v in d if v!=b)])
    assert H==tuple(q['added'])
    for h in (0,1): V[j^k^h]|={e(M[u],M[v])for u,v in W[h]}
    V[j].add(H);return n+m-1,V

def colour(C,k,n,E):
    assert len(C)==n and set(C)<=set(range(k)) and all(C[u]!=C[v]for u,v in E)

def main():
    for f in sorted(P.glob('control-*.json')):
        z=json.loads(f.read_text());n,V=glue(z['hajos']);assert n==z['n']
        check_pages(n,V)
        H=set()
        for edge,j in z['actual_contacts']:
            t=tuple(edge);assert t not in V[0]|V[1];H.add(t);V[j].add(t)
        assert V==[set(map(tuple,z[f'edges_part{j}']))for j in (1,2)]
        check_pages(n,V);E=set.union(*V)
        colour(z['colouring9'],9,n,E)
        assert H=={tuple(x['edge'])for x in z['individually_active_contacts']}
        for x in z['individually_active_contacts']:
            u,v=x['edge'];C=x['colouring9']
            colour(C,9,n,E-{(u,v)});assert C[u]==C[v]
        print(f.name,n,len(E),'pages',list(map(len,V)),len(H),'individually active contacts')
if __name__=='__main__':main()
