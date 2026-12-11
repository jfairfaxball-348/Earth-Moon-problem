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

def main():
    D=json.loads(Path(__file__).with_name('certificate.json').read_text())
    F=verify_pages(D)
    n=D['n'];r=D['apex']
    assert n==20 and r==19 and len(F)==98
    W=[{v if u==i else u for u,v in F if i in (u,v)}for i in range(n)]
    assert W[r]==set(range(n))-{r}
    H=F-{edge(r,v)for v in W[r]};assert len(H)==79
    assert next(words(n-1,H,7),None) is None
    assert not any(all(e in H for e in itertools.combinations(K,2))for K in itertools.combinations(range(n-1),7))
    assert any(all(e in H for e in itertools.combinations(K,2))for K in itertools.combinations(range(n-1),6))
    w=D['word9'];assert len(w)==n and all(0<=c<9 for c in w) and all(w[u]!=w[v]for u,v in F)
    for i,h in enumerate(D['deletions']):
        assert len(h)==n and h[i] is None and all(j==i or type(c)==int and 0<=c<8 for j,c in enumerate(h))
        assert all(i in (u,v) or h[u]!=h[v]for u,v in F)
    assert len(D['deletions'])==n
    assert sorted(i for i,x in enumerate(W)if len(x)==8)==D['degree_eight']
    assert len(D['degree_eight'])==10
    Y={tuple(a):w for a,w in D['edge_deletions']}
    assert len(Y)==len(D['edge_deletions'])==len(F) and set(Y)==F
    for e,w in Y.items():
        assert len(w)==n and all(0<=c<8 for c in w) and all(w[u]!=w[v]for u,v in F-{e})
    print('20/98 exactly nine and critical: every one-edge and one-vertex deletion has a proper eight-colouring')
    print('Two labelled rotations, clique-six body and ten degree-eight sites independently verified')

def weld():
    D=json.loads(Path(__file__).with_name('separator_weld.json').read_text())
    F=verify_pages(D);n=D['n'];r=D['apex'];ref=D['ref'];j=D['separating_page']
    row=D['row'];R=verify_pages(row);assert row['n']==14 and len(R)==70
    old=set(range(n-row['n']+len(D['overlap'])));assert len(old)==29
    S=dict(D['overlap']);assert len(S)==len(set(S.values()))==3 and set(S.values())<=old
    M=S|dict(zip(sorted(set(range(row['n']))-S.keys()),sorted(set(range(n))-old),strict=True))
    assert r in old and ref==M[row['ref']] and ref not in old and edge(r,ref) in F
    oldF={e for e in F if set(e)<=old};assert len(oldF)==138
    assert n==40 and len(F)==206 and F==oldF|{edge(M[a],M[b])for a,b in R}|{edge(r,ref)}
    assert all(edge(r,i) in F for i in old-{r})
    assert r==len(old)-1 and next(words(r,{e for e in oldF if r not in e},7),None) is None
    a=D['word9'];assert len(a)==n and all(0<=c<9 for c in a) and all(a[u]!=a[v]for u,v in F)
    vals=set()
    for w in words(row['n'],R,9):
        matches=[t for t in row['slots'] if w[t]==w[row['ref']]]
        assert len(matches)==1;vals.add(matches[0])
    assert vals==set(row['slots']) and len(vals)==5
    Q={tuple(e)for e in D['pages'][j]};A=set(S.values());J=set(range(n))-A
    reachable={ref};active=[ref]
    for u in active:
        for v in J-reachable:
            if edge(u,v) in Q:reachable.add(v);active.append(v)
    assert not reachable&{M[b]for b in row['slots']}
    assert all(D['passive'] not in e for e in Q-{edge(M[a],M[b]) for a,b in R} if set(e)<=old)
    print('40/206 weld: real apex-reference edge, three used shared sites, whole reference-to-tips separator on one layer')

if __name__=='__main__':
    main()
    weld()
