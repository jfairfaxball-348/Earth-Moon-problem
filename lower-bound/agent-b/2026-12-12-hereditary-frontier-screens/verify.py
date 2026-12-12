#!/usr/bin/env python3
"""Replay the literal hereditary obstruction: no dependencies outside the standard library."""
import json
from itertools import combinations
from pathlib import Path
from rank_and_rotation import chart, edges, edge, sulanke, sheet

def main():
    X=json.loads(Path(__file__).with_name('certificates.json').read_text())
    dark=X['stock_dark']; D=[edges(p,12)for p in dark['pages']]
    assert len(D)==2 and not D[0]&D[1]
    for p,r in zip(D,dark['rot']):sheet(12,p,r)
    E0=D[0]|D[1];T=set(dark['tips'])
    assert len(E0)==58 and len(T)==3 and all(q not in E0 for q in combinations(sorted(T),2))
    cap=3*12-6
    # Max edge count of a disconnected simple planar order-t graph from all
    # possible component sizes. Each sheet of a split of 12/58 is connected.
    F=[0]+[-1]*12
    for t in range(1,13):
        F[t]=max(F[t-s]+(0 if s==1 else 1 if s==2 else 3*s-6)for s in range(1,t+1))
    disc=max(F[s]+F[12-s]for s in range(1,12))
    assert 58-cap==28>disc==27
    # Every p>=2 extra literal overlap is too dense. For exactly one
    # extra share the duplicate budget is saturated and the proof uses
    # the separator triangle rather than trusting an embedding.
    assert all(p*(p-1)//2+p+min(2,p)<6*p-4 for p in range(2,10))
    assert 6-4==2
    assert 50+11==61>6*12-12

    for q in X['receivers']:
        E=chart(q)
        S=set(q['shadow_body']);x,y,z=q['tips'];u,v=q['outlets']
        assert len(S)==11 and {u,v}<=S and not S&{x,y,z}
        M={v:i for i,v in enumerate(sorted(S))}
        H={edge(M[a],M[b])for a,b in E if {a,b}<=S}
        assert len(H)==50;sulanke(H)
        assert (min(u,v),max(u,v)) in E
        outside=E&set(combinations(sorted(S|{x,y,z}),2))
        looking={e for e in outside if set(e)&{x,y,z}}
        expect={edge(x,a)for a in S-{u,v}}|{edge(t,a)for t in (y,z)for a in (u,v)}|{edge(y,z)}
        assert looking==expect and len(outside)==64
        print('native',q['n'],len(E),'has literal 14/64 shadow',sorted(S|{x,y,z}))
    assert {(q['n'],sum(map(len,q['pages'])))for q in X['receivers']}=={(17,70),(33,160),(51,250)}
if __name__=='__main__':main()
