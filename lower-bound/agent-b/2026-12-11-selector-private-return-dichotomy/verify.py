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

def reachable(start,edges):
    adj={}
    for u,v in edges:
        adj.setdefault(u,set()).add(v)
        adj.setdefault(v,set()).add(u)
    R={start};queue=[start]
    for v in queue:
        for w in adj.get(v,()):
            if w not in R:
                R.add(w);queue.append(w)
    return R

def main():
    D=json.loads(Path(__file__).with_name('certificate.json').read_text())
    row=D['row'];F=verify_pages(row)
    r,u,v=row['ref'],*row['slots'];assert len({r,u,v})==3
    assert (len(row['rot'][0]),len(F))==(12,59)
    opts=set()
    for w in words(12,F,9):
        T={x for x in (u,v) if w[x]==w[r]}
        assert len(T)==1
        opts|=T
    assert opts=={u,v}
    assert all({u,v}<=reachable(r,P) for P in row['pages'])
    print('Agent A 12/59 actual two-choice row: both branches occur; both tips return to the reference on each archived layer')

    C=D['cone'];F=verify_pages(C);r=C['apex'];n=C['n']
    B={e for e in F if r not in e}
    assert n==29 and r==28 and len(F)==138 and len(B)==110
    assert F-B=={(u,r) for u in range(r)}
    assert B=={edge(*e)for p in C['body_source']['pages']for e in p}
    a=C['word9'];assert len(a)==n and all(0<=c<9 for c in a) and all(a[u]!=a[v]for u,v in F)
    assert all(a[u]!=a[r]for u in range(r))
    assert next(words(r,B,7),None) is None
    clique=lambda k: next((q for q in itertools.combinations(range(r),k) if all(e in B for e in itertools.combinations(q,2))),None)
    assert clique(6) and clique(7) is None
    print('28/110 rank-eight body has clique number six; 29/138 cone is exactly nine with both sheets verified')

if __name__=='__main__':main()
