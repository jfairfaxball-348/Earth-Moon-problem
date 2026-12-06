"""Validate every labelled permutation directly, without prefix envelopes."""
import argparse, collections, gzip, hashlib, itertools, json
from pathlib import Path
import networkx as nx


def main():
    p=argparse.ArgumentParser()
    p.add_argument('archive',type=Path)
    a=p.parse_args()
    z=json.loads(gzip.decompress(a.archive.read_bytes()))
    root=z['donor']
    n=root['n']
    A,B=[set(map(tuple,root[f'edges_part{i}'])) for i in (1,2)]
    for E in (A,B):
        assert all(0<=u<v<n for u,v in E)
        G=nx.Graph()
        G.add_nodes_from(range(n))
        G.add_edges_from(E)
        assert nx.check_planarity(G)[0]
    D=[collections.Counter(v for e in F for v in e) for F in (A,B)]
    f,s=D
    assert n==68 and len(A|B)==349 and not A&B and min(f[v]+s[v] for v in range(n))==9
    assert len(root['palettes'])==1
    P=root['palettes'][0]
    assert len(P)==n and set(P)<=set(range(8)) and all(P[u]!=P[v] for u,v in A|B)
    ds=hashlib.sha256(json.dumps([n,sorted(A),sorted(B)],separators=(',',':')).encode()).hexdigest()
    expected={
        'page2-dominant':sorted((v for v in range(n) if f[v]<=5),key=lambda v:(-s[v],-f[v],v))[:8],
        'full-pressure':sorted(range(n),key=lambda v:(-(f[v]+s[v]),-min(f[v],s[v]),v))[:8],
    }
    assert set(z['receipts'])==set(expected)
    for mode,r in z['receipts'].items():
        assert r['n']==n and r['colours']==9 and r['pages_sha256']==ds
        assert not (r['leads'] or r['pending'] or r['prefix'])
        group=expected[mode]
        assert r['groups']==[group]
        C=r['palettes']
        assert all(len(c)==n and set(c)<=set(range(9)) for c in C)
        M={tuple(prefix):idx for prefix,idx in r['covered']}
        assert len(M)==len(r['covered'])
        assert all(0<=idx<len(C) for idx in M.values())
        P=list(range(n))
        reached=set()
        count=0
        for perm in itertools.permutations(group):
            for u,w in zip(group,perm):P[u]=w
            keys=[perm[:j] for j in range(8) if perm[:j] in M]
            assert len(keys)==1
            k=keys[0]
            reached.add(k)
            c=C[M[k]]
            assert all(c[u]!=c[v] for u,v in A)
            assert all(c[P[u]]!=c[P[v]] for u,v in B)
            count+=1
        assert reached==set(M) and count==40320
        print(mode,group,count,'literal checked alignments; donor digest',ds)


if __name__=='__main__':
    main()
