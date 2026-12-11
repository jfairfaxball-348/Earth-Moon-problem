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

