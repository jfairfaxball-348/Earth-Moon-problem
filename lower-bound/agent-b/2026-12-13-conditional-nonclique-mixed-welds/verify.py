#!/usr/bin/env python3
"""Conditional quota and genuine mixed-size Agent A/B palette welds."""
from itertools import combinations,product
from pathlib import Path
from base64 import b85decode
from gzip import decompress
from controls import geom,word
from rotation import edge,edges
import json
P=Path(__file__).resolve().parent

def K(U):return set(combinations(sorted(U),2))
def bank5(U):
    H=U[:2];C=U[2:]
    return K(H)|{edge(a,b)for a,b in product(H,C)}|{edge(a,b)for a,b in zip(C,C[1:]+C[:1])}

def single(d):
    n=d['n'];E=geom(d);word(d,E,8)
    A=d['input'];B=d['rim'];U=d['source']['bank']
    assert n==13 and sorted(A+B+U)==list(range(n))
    assert len(A)==len(B)==3 and len(U)==7
    a=A[-1];p,=d['omitted']
    assert p in U
    J=bank5(U)|K(A)|K(B)|{edge(u,v)for u,v in product(A+B,U)}
    assert E==J-{edge(a,p)} and len(E)==63
    assert all(not K(T)<=E for T in combinations(range(n),8))
    # All bank vertices except p see both triangles. At p the unique
    # spare boundary colour is a's, provided it does not occur on B.
    # Bank K2+C5 requires five; bank minus p requires exactly four.
    # If p!=a every bank hue is outside both rims, so overlap>=2.
    # If p=a, the colour of a is absent from B and one overlap suffices.
    # Explicit words show the two qualitatively different branches.
    out=d['branch_words']
    assert set(out)=={'coincide-one','differ-two'}
    for tag,w in out.items():
        assert len(w)==n and all(0<=h<9 for h in w) and all(w[i]!=w[j]for i,j in E)
        ov=len({w[u]for u in A}&{w[u]for u in B})
        assert (w[a]==w[p],ov)==((True,1)if tag=='coincide-one' else (False,2))
    print('Native guarded nonclique double quota',n,len(E),a,p)

def mixed(d):
    n=d['n'];E=geom(d);word(d,E,9)
    h=d['head'];e0=geom(h);rims=h['rims'];guards=h['guards']
    assert len(rims)==3 and len(guards)==2
    assert all(len(v)==4 and K(v)<=e0 for v in rims+guards)
    for i,g in enumerate(guards):
        for t in rims[i:i+2]:
            assert not set(g)&set(t) and K(g+t)<=e0
    # Three four-cliques on a real chain: at most one hue changes
    # at each step, so at least two persist in all three.
    q=d['tail'];e1=geom(q)
    I=q['A'];B=q['B'];C=q['bank']
    assert len(I)==2 and len(B)==3 and len(C)==7
    assert bank5(C)|K(I)|K(B)|{edge(u,v)for u,v in product(I+B,C)}<=e1
    F=dict(d['tail_map']);assert set(F)==set(range(q['n'])) and len(set(F.values()))==q['n']
    seam=set(d['input_edge'])
    assert set(F[u]for u in I)==seam==set(F.values())&set(range(h['n']))
    assert seam<=set(rims[-1]) and K(seam)<=e0
    assert E==e0|{edge(F[u],F[v])for u,v in e1}
    flags=[edge(F[a],F[b])for a,b in q['flags']]
    assert [list(f)for f in flags]==d['flags']
    assert set(d['modes'])=={'1','2','3','4','5'}
    for k,w in d['modes'].items():
        assert len(w)==n and all(0<=x<9 for x in w) and all(w[u]!=w[v]for u,v in E)
        assert int(k)==sum((1<<i)for i,(u,v)in enumerate(flags)if w[u]==w[v])
    print('Native mixed four-palette / quota weld',n,len(E),[len(q)for q in d['pages']])

if __name__=='__main__':
    d=json.loads(decompress(b85decode(''.join((P/'charts.b85').read_text().split()))))
    single(d['guard'])
    for v in d['mixed']:mixed(v)
