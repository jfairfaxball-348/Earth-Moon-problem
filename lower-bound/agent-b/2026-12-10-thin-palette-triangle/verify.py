#!/usr/bin/env python3
"""Check the native ordinary-nine conditional XOR without a SAT solver."""
import itertools as I
import json
from pathlib import Path
from rotation_replay import edge,verify_pages

def verify(d):
    n=d['n'];E=verify_pages(d)
    F=d['source_labels']; M={u:i for i,u in enumerate(F)}
    assert len(F)==len(M)==n==14 and len(E)==60
    assert {edge(F[a],F[b])for a,b in E}==set(map(tuple,d['source_edges']))
    def p2(names):return set(I.combinations(sorted(names),2))
    assert len(set(d['clique8']))==8 and p2(d['clique8'])<=E
    w=d['word'];assert len(w)==n and all(0<=c<8 for c in w) and all(w[a]!=w[b]for a,b in E)
    cond=[(M[a],M[b])for a,b in d['conditions']];assert cond==[(M[6],M[12]),(M[5],M[13])]
    assert [list(p)for p in cond]==d['marks']
    f={v:v for v in range(n)};f[M[12]]=M[6];f[M[13]]=M[5]
    E1={edge(f[a],f[b])for a,b in E}
    N={M[v]for v in [3,5,6,7,14,15,16,17,18]}
    assert p2(N)<=E1  # Conditional names are nine distinct hues.
    R=d['receiver'];assert R==[M[u]for u in [19,20,21]] and p2(R)<=E
    opts=[set(x)for x in d['lists']]
    for v,Q in zip(R,opts):
        assert {u for u in N if edge(v,u)in E1}==N-Q
    T={z for z in I.product(*(sorted(x)for x in opts))if len(set(z))==3}
    assert T=={tuple(M[v]for v in Q)for Q in [[14,16,7],[16,7,14]]}
    seen=set()
    for w in d['active_words']:
        assert len(w)==n and all(0<=c<9 for c in w) and all(w[a]!=w[b]for a,b in E)
        assert all(w[a]==w[b] for a,b in cond)
        v={w[u]:u for u in N}
        assert len(v)==9;seen.add(tuple(v[w[u]] for u in R))
    assert T==seen
    for a in d['reserve_extensions']:
        P=dict(n=n,pages=[q[:] for q in d['pages']],rot=d['rot'][:]);h=a['owner'];g=tuple(a['edge'])
        assert g not in E;P['pages'][h].append(a['edge']);P['rot'][h]=a['rot']
        assert verify_pages(P)==E|{g}
    print('14/60 biplanar, exact eight; two conditional nine modes and three edge apertures')
if __name__=='__main__':verify(json.loads(Path(__file__).with_name('certificate.json').read_text()))
