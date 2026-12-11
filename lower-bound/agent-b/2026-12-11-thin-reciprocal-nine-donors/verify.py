#!/usr/bin/env python3
"""Independently replay native rotations and exhaustive ordinary eight-colouring."""
import itertools as I,json
from pathlib import Path
from rotation_replay import verify_pages,edge

def try8(n,E,clique):
    assert len(set(clique))==len(clique) and all(edge(a,b)in E for a,b in I.combinations(clique,2))
    D=[set()for _ in range(n)]
    for a,b in E:D[a].add(b);D[b].add(a)
    w=[-1]*n
    for c,u in enumerate(clique):w[u]=c
    calls=0
    def go(U,k):
        nonlocal calls
        calls+=1
        if not U:return True
        forbid={u:{w[v]for v in D[u]if w[v]>=0}for u in U}
        v=max(U,key=lambda v:(len(forbid[v]),len(D[v]&U),len(D[v]),-v))
        # Already named colours are distinguished; all unused colours symmetric.
        for c in range(min(8,k+1)):
            if c in forbid[v]:continue
            w[v]=c
            if go(U-{v},max(k,c+1)):return True
        w[v]=-1
        return False
    answer=go(set(range(n))-set(clique),len(clique))
    return answer,calls

def main():
    d=json.loads(Path(__file__).with_name('certificate.json').read_text())
    host=verify_pages(d['host']);printed=0
    for g in d['bodies']:
        F=verify_pages(g);L=g['original_labels'];n=g['n']
        assert n==20 and len(F)==97 and len(L)==len(set(L))==n
        assert {edge(L[a],L[b])for a,b in F}<=host
        w=g['word9'];assert len(w)==n and all(type(c)is int and 0<=c<9 for c in w)
        assert all(w[a]!=w[b]for a,b in F)
        possible,calls=try8(n,F,g['clique'])
        assert not possible
        if g.get('isolate')is not None:
            u,j=g['isolate'];assert 0<=u<n and j in (0,1) and all(u not in e for e in g['pages'][j])
            assert sum(u in e for e in g['pages'][1-j])==8
            # The active sheet's actual edges give eight possible grafts.
        printed+=1
        print(f"rank exactly nine {n}/{len(F)}; {calls} exhaustive 8-colour recursion calls; isolate={g.get('isolate')}")
    assert printed==2
if __name__=='__main__':main()
