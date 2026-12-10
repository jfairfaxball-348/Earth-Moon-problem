#!/usr/bin/env python3
"""Replay planar layers, last-edge Kempe routes, nine-core and real escapes."""
import itertools as I,json
from pathlib import Path
from rotation_replay import verify_pages,edge
from reserved_support_core import peel,extend_escape

def verify(d):
    n=d['n'];E=verify_pages(d);r=tuple(d['reserve']);u,v=r
    assert r in E and list(r) in d['pages'][d['reserve_owner']]
    H=E-{r}
    w=d['rank9_before']
    assert len(w)==n and all(0<=x<9 for x in w)
    assert all(w[a]!=w[b]for a,b in H) and w[u]==w[v]
    S,order,N=peel(n,E)
    assert sorted(S)==d['core']
    if not set(r)<=S:
        z=extend_escape(n,E,r,w)
        assert z and all(z[a]!=z[b]for a,b in E)
    routes=d['paths']
    assert sorted(map(int,routes))==sorted(set(range(9))-{w[u]})
    for h,J in routes.items():
        c=int(h)
        assert len(J)>=3 and len(J)==len(set(J)) and J[0]==u and J[-1]==v
        assert all(edge(a,b)in H for a,b in zip(J,J[1:]))
        assert [w[a]for a in J]==[w[u]if j%2==0 else c for j in range(len(J))]
    for a in d['escapes']:
        assert len(a)==n and all(0<=x<9 for x in a) and all(a[x]!=a[y]for x,y in E)
    assert d['escapes']
    if 'swaps'in d:
        J=[set()for _ in range(n)]
        for a,b in H:J[a].add(b);J[b].add(a)
        W=w.copy()
        for a,b,S0 in d['swaps']:
            S0=set(S0);grow=[min(S0)];T=set(grow)
            for u0 in grow:
                for v0 in J[u0]:
                    if v0 not in T and W[v0]in (a,b):
                        T.add(v0);grow.append(v0)
            assert T==S0 and all(W[x]in (a,b)for x in T)
            W=[((a if c==b else b)if z in T else c)for z,c in enumerate(W)]
            assert all(W[x]!=W[y]for x,y in H)
        assert W in d['escapes'] and W[u]!=W[v]
    return n,len(E),len(S),list(r)
if __name__=='__main__':
 for r in json.loads(Path(__file__).with_name('certificate.json').read_text()):
  print('verified native last-edge control',*verify(r))
