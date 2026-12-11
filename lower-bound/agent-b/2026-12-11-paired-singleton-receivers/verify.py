"""Standalone replay of two-layer rotations and exact receiver relation."""
import itertools as I, json
from pathlib import Path
from rotation_replay import verify_pages
D=Path(__file__).parent
K=set(range(5)); B=set(range(5,12))
clique=lambda U:set(I.combinations(sorted(U),2))
rows=json.loads((D/'receivers.json').read_text())
for d in rows:
    F=verify_pages(d); n=d['n']; P=d['probe']
    assert K|B|set(P)==set(range(n)) and len(P)==n-12
    H=F&clique(B)
    assert {5,6,7,8,9,10,11}==B and len(H)==11
    assert clique(K)|set(I.product(K,B))<=F
    assert all(clique(Q)&H for Q in I.combinations(sorted(B),3))
    assert not any(all(w[u-5]!=w[v-5] for u,v in H) for w in I.product(range(3),repeat=7))
    body=set(); named=set(); singleton_sites=set()
    O=list(map(set,d['omitted'])); S=list(map(set,d['hue_options']))
    assert all(a<=B and clique(a)<=H for a in O)
    assert all(not a&b for a,b in I.combinations(O,2))
    assert all(s<=K and s for s in S)
    for p,o,s in zip(P,O,S):
        N={x for x in K|B if tuple(sorted((p,x))) in F}
        assert N==(B-o)|(K-s)
    T=[e for e in F if set(e)<=set(P)]
    w=d['word9']
    assert len(w)==n and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in F)
    for w in I.product(range(5,9),repeat=7):
        if any(w[u-5]==w[v-5] for u,v in H):continue
        C={**{x:x for x in K},**dict(zip(sorted(B),w))}
        lone,=[u for u in B if w.count(C[u])==1]
        singleton_sites.add(lone)
        L=[s|({C[lone]} if lone in o else set()) for s,o in zip(S,O)]
        for word in I.product(*L):
            Y=dict(zip(P,word))
            if any(Y[u]==Y[v] for u,v in T):continue
            assert sum(c>=5 for c in word)<=1
            if not S[0]&S[1]: assert word[0]!=word[1]
            body.add(tuple(c>=5 for c in word))
            named.add(tuple(c if c<5 else '*' for c in word))
    assert body and singleton_sites
    if d['kind']=='disjoint':
        assert not T and not S[0]&S[1] and len(body)==3
    print(n,len(F),list(map(len,d['pages'])),d['kind'],sorted(singleton_sites),
          'foreign statuses',sorted(body),'exact named words',sorted(named,key=repr))
