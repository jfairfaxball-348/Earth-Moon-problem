#!/usr/bin/env python3
"""Independent rotations, exact chromatic ranks and source selector checks."""
import itertools
import json
from pathlib import Path
from rotation_replay import edge,verify_pages

def words(n,edges,k):
    adj=[set() for _ in range(n)]
    for u,v in edges:
        adj[u].add(v);adj[v].add(u)
    at=[-1]*n
    def walk(left,used):
        if not left:
            yield tuple(at);return
        seen={v:{at[u] for u in adj[v] if at[u]>=0} for v in left}
        v=max(left,key=lambda v:(len(seen[v]),len(adj[v]),v))
        for c in range(min(k,used+1)):
            if c not in seen[v]:
                at[v]=c
                yield from walk(left-{v},max(c+1,used))
        at[v]=-1
    yield from walk(set(range(n)),0)

def proper(w,n,E,k):
    return len(w)==n and all(0<=c<k for c in w) and all(w[u]!=w[v]for u,v in E)

def matches(P,w):
    return [q for q in P if w[q[0]]==w[q[1]]]

def main():
    d=json.loads(Path(__file__).with_name('certificate.json').read_text())
    n=d['n'];F=verify_pages(d);P=list(map(tuple,d['ports']));Q=[list(map(tuple,s))for s in d['sides']]
    B=d['baseline'];G={tuple(e)for e in B['edges']}
    assert n==38 and len(F)==212 and len(G)==206 and P==Q[0]+Q[1]
    assert len(Q[0])==11 and len(Q[1])==12 and len(set(P))==23
    assert F==G|{tuple(e)for e in d['added_total']}
    for e,w in zip(P,B['old_modes'],strict=True):
        assert proper(w,n,G,9) and matches(P,w)==[e]
    two=d['exact_two_example'];v=two['word9']
    assert proper(v,n,F,9) and len(two['modes'])==2
    assert [i for i,e in enumerate(P)if e in matches(P,v)]==two['modes']
    H={tuple(e)for e in d['local_body']};assert len(H)==79
    assert next(words(19,H,7),None) is None
    assert next(words(19,H,8),None) is not None
    for z,E in [(d,F),*[(a,verify_pages(a))for a in d['controls']]]:
       s,t=d['poles'];assert edge(s,t)in E
       assert all(edge(w,p)in E for w in range(n)if w not in (s,t) for p in (s,t))
       for M,R in zip(d['body_maps'],Q,strict=True):
           assert len(M)==len(set(M))==19 and not {s,t}.intersection(M)
           E0={edge(M[u],M[v])for u,v in H}
           assert set(R)<=E0 and E0-set(R)<=E
       assert proper(z['word8'],n,E,8) and proper(v,n,E,9)
       # The common two poles consume two distinct hues. A gap-free side would
       # give a seven-colouring of H. Hence both sides have a match, and the
       # provided word with exactly two matches attains the new lower limit.
       print(n,len(E),'two real activated sides in all nine-colourings; minimum two agreements, admits eight')
    assert [len(verify_pages(t))for t in d['controls']]==[208,207]
if __name__=='__main__':main()
