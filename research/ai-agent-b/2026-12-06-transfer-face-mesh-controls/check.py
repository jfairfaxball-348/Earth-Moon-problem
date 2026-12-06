"""Independent literal replay of protected interior page meshes."""
import argparse,collections,gzip,json,itertools
from pathlib import Path
import networkx as nx


def E(rows):
    return {tuple(sorted(u)) for u in rows}


def vertex_faces(n,edges):
    G=nx.Graph()
    G.add_nodes_from(range(n))
    G.add_edges_from(sorted(edges))
    b,emb=nx.check_planarity(G)
    assert b
    seen=set();out=[]
    for u in emb:
        for v in emb.neighbors_cw_order(u):
            if (u,v) not in seen:out.append(tuple(emb.traverse_face(u,v,seen)))
    return out


def add(n,edges,steps):
    F=vertex_faces(n,edges)
    W={i for i in range(n)}
    A=edges.copy()
    for v,f in steps:
        f=tuple(f)
        assert v not in W and f in F and len(set(f))==len(f) and len(f)>=3
        W.add(v)
        F.remove(f)
        for u,w in zip(f,f[1:]+f[:1]):
            A.add(tuple(sorted((u,v))))
            F.append((u,w,v))
    return A


def core(n,N,F):
    G=nx.Graph()
    G.add_nodes_from(range(N))
    G.add_edges_from(F)
    while True:
        gone=[u for u,d in G.degree() if u>=n and d<9]
        if not gone:return sorted(G)
        G.remove_nodes_from(gone)


def replay(roots, r):
    root=roots[r['root']]
    n=root['n'];N=r['mesh_order']
    A,B=[E(root[f'edges_part{i}']) for i in (1,2)]
    assert not A&B
    p0=r['first_insertions'];p1=r['second_insertions']
    assert sorted(u for u,f in p0)==sorted(u for u,f in p1)==list(range(n,N))
    a=add(n,A,p0);b=add(n,B,p1)
    p=r['second_image']
    assert sorted(p)==list(range(n,N))
    def move(u):return u if u<n else p[u-n]
    b={tuple(sorted((move(u),move(v)))) for u,v in b}-a
    assert A<=a and B<=b and not a&b
    vertex_faces(N,a);vertex_faces(N,b)
    V=core(n,N,a|b)
    assert V==r['old_labels']
    loc={u:i for i,u in enumerate(V)}
    A0={tuple(sorted((loc[u],loc[v]))) for u,v in a if u in loc and v in loc}
    B0={tuple(sorted((loc[u],loc[v]))) for u,v in b if u in loc and v in loc}
    assert r['n']==len(V) and A0==E(r['edges_part1']) and B0==E(r['edges_part2'])
    C=r['colouring9']
    assert len(C)==len(V) and set(C)<=set(range(9))
    assert all(C[u]!=C[v] for u,v in A0|B0)
    D=collections.Counter(v for e in a|b for v in e)
    merit=[len(V)-n,sum(min(9,D[v]) for v in range(n,N)),
           min(D[v] for v in range(n,N)),len(a|b)]
    assert merit==r['merit']
    return n,N,len(V),len(V)-n,len(A0|B0),len(set(C))


def main():
    p=argparse.ArgumentParser()
    p.add_argument('archive',type=Path)
    a=p.parse_args()
    D=json.loads(gzip.decompress(a.archive.read_bytes()))
    old=D['old_root'];n=old['n']
    O=[E(old[f'edges_part{i}']) for i in (1,2)]
    G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(set.union(*O))
    assert n==38 and len(set.union(*O))==193 and max(map(len,nx.find_cliques(G)))==6
    for P in D['roots'].values():
        F=[x.copy() for x in O]
        assert len(P['moves'])==2
        for j,e in P['moves']:
            e=tuple(e);F[j].remove(e);F[1-j].add(e)
        assert F==[E(P[f'edges_part{i}']) for i in (1,2)] and not F[0]&F[1]
    for r in D['controls']:
        print('verified root/mesh/core/new-core/edges/colours',*replay(D['roots'],r))


if __name__=='__main__':
    main()
