#!/usr/bin/env python3
"""Replay two opposite-isolate polarities and their entire shared interface."""
import itertools as I,json
from pathlib import Path
from rotation_replay import verify_pages,edge

def K(V):
    return set(I.combinations(sorted(V),2))

def P(x):
    return tuple(map(tuple,x))

def subset_rank(bits,L):
    return sum(1<<i for i,(u,v) in enumerate(L) if bits[u]==bits[v])

def witnesses(d,E,L,allowed):
    vis=set()
    for k,w in d['witnesses'].items():
        if w is None:continue
        assert len(w)==d['n'] and all(type(c) is int and 0<=c<9 for c in w)
        assert all(w[u]!=w[v]for u,v in E)
        r=subset_rank(w,L)
        assert r==int(k);vis.add(r)
    assert vis==allowed

def open_clause(o):
    Q=verify_pages(o)
    assert o['n']==10 and Q==K(range(10))-{(0,5),(1,6),(2,7)}
    assert all(2 not in e for e in o['pages'][0]) and all(7 not in e for e in o['pages'][1])
    # At least one disjoint omitted pair must match in all proper 9-colourings.
    return Q

def nand(d):
    Q=verify_pages(d);L=P(d['ports']);G=P(d['gaps']);t=len(L)
    assert t in (2,3) and d['n']==10+t and len({v for e in G for v in e})==2*t
    assert L==tuple((u,10+i)for i,(u,v) in enumerate(G))
    assert Q==K(range(10))-{edge(*e)for e in G}|{edge(v,10+i)for i,(u,v) in enumerate(G)}
    H=list(range(10))+[u for u,v in G]
    assert {edge(H[u],H[v])for u,v in Q}==K(range(10))
    # Thus all matches would produce the ten-clique, not merely a nine-clique.
    witnesses(d,Q,L,set(range((1<<t)-1)))
    return Q

def reciprocal(d,OR,NAND,nrec):
    Q=verify_pages(d);T=d['map'];glue={0,2,5,7}
    assert len(set(T))==13 and set(T)&set(range(10))==glue and set(T)|set(range(10))==set(range(19))
    assert d['n']==19 and Q==OR|{edge(T[u],T[v])for u,v in NAND}
    f=P(d['ports']);assert f[:3]==((2,7),(0,5),(1,6))
    assert tuple(edge(T[u],T[v])for u,v in nrec['ports'])==(f[0],f[1],f[3])
    # Positive clause x|y|z, negative clause !x|!y|!w.
    witnesses(d,Q,f,{m for m in range(16) if m&7 and m&11!=11})
    print('19/86 exact reciprocal clauses, with two whole pairs physically shared')

def shared_five(d):
    Q=verify_pages(d);X,Y=d['maps']
    assert d['n']==15 and set(X)&set(Y)==set(range(5)) and set(X)|set(Y)==set(range(15))
    A={(0,1),(2,3)}
    assert Q==(K(X)-A-{(4,5)})|(K(Y)-A-{(4,10)})
    assert tuple(d['last'])==(5,10) and (5,10) not in Q
    witnesses(d,Q,P(d['flags']),{0,1,2,3})
    # If 0!=1 and 2!=3 then each ten-label arm needs its third match,
    # so 5=4=10. The actual final edge 5-10 does not have a certified split.
    assert d['witnesses']['0'][5]==d['witnesses']['0'][4]==d['witnesses']['0'][10]
    print('15/76 actual five-vertex seam, conditional copy of a common colour to both tips')

def main():
    d=json.loads(Path(__file__).with_name('certificate.json').read_text())
    O=open_clause(d['or3']);n2=d['nand2'];n3=d['nand3'];nand(n2);N=nand(n3)
    assert all(2 not in e for e in n3['pages'][0]) and all(11 not in e for e in n3['pages'][1])
    assert len(N)==45 and len(verify_pages(n2))==45
    reciprocal(d['reciprocal'],O,N,n3);shared_five(d['five_root'])
    print('10/42 positive, 12/45 negative, and 13/45 negative primitive charts all replay')
if __name__=='__main__':main()
