"""Replay each labelled two-page lift against its earlier exact-ten target."""
import base64
import gzip
import json
from pathlib import Path
import networkx as nx

def raw(p):
    return json.loads(gzip.decompress(base64.b64decode(p.read_text())))

def e(u,v):
    assert u!=v
    return tuple(sorted((u,v)))

def run(f,target):
    z=raw(f);q=raw(target);n=z['n'];N=q['n'];J=z['quotient_map']
    P=[{tuple(x)for x in z[f'edges_part{j}']}for j in(1,2)]
    assert len(P[0])==len(z['edges_part1']) and len(P[1])==len(z['edges_part2'])
    assert len(J)==n and set(J)==set(range(N))and J[:20]==list(range(20))
    assert not P[0]&P[1]and all(0<=u<v<n for W in P for u,v in W)
    for W in P:
        G=nx.Graph(sorted(W));G.add_nodes_from(range(n))
        ok,R=nx.check_planarity(G);assert ok;R.check_structure()
    E=set.union(*P);T={tuple(f)for f in q['edges']}
    proj={e(J[u],J[v]):(u,v)for u,v in E}
    assert set(proj)==T and len(E)==len(T)
    c=z['colouring9'];assert len(c)==n and all(0<=k<9 for k in c)
    assert all(c[u]!=c[v]for u,v in E)
    c0=q['colouring10'];assert all(c0[u]!=c0[v]for u,v in T)
    tile=q['tile'];rows={i:set(v)for i,v in z['actual_mounted_roles']};assert set(rows)==set(range(len(q['maps'])))
    E0={tuple(f)for f in tile['edges']};p=tile['probe']
    possible={p,*tile['outputs'],tile['borrow'],tile['reserve']}
    assert all(R<=possible for R in rows.values())
    for i,M in enumerate(q['maps']):
        for u in rows[i]:
            hits=[M[u] in proj[e(M[a],M[b])]for a,b in E0 if u in(a,b)]
            assert hits and any(hits)
            if u!=p:assert all(hits)
    print(N,len(T),'target; proper-nine lift',n,*map(len,P),
          'rows with original probe contacts',sum(p in W for W in rows.values()))

if __name__=='__main__':
    D=Path(__file__).resolve().parent
    examples=[
        ('lift-of-325.json.gz.b64',D.parent/'2026-12-07-a-smaller-screened-five-bank-target'/'actual-axis-spread-five-banks-325-1937.json.gz.b64'),
        ('lift-of-425.json.gz.b64',D.parent/'2026-12-07-spread-safe-shared-roles-across-physical-wings'/'actual-axis-spread-five-banks-425-2527.json.gz.b64'),
    ]
    for file,target in examples:
        q=D/file
        if q.exists():run(q,target)
