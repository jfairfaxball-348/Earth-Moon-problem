#!/usr/bin/env python3
import json
from itertools import combinations
from pathlib import Path
from rotation_replay import verify_pages, edge

def shape(adjacent):
    hubs=set(range(1,7))
    E=set(combinations(sorted(hubs),2))
    E|={edge(h,v) for h in hubs for v in range(8,12)}
    E|={(8,9),(9,10),(10,11)}|{(0,v) for v in hubs|{8,11}}
    E|={edge(w,v) for w in (7,13) for v in (4,5,6,8,11)}
    E|={edge(12,v) for v in (0,1,2,3,9,10)}
    if adjacent: E.add((7,13))
    return E

def words(E,k):
    N=[{b if a==u else a for a,b in E if u in (a,b)} for u in range(14)]
    w={u:u-1 for u in range(1,7)}
    def rec():
        if len(w)==14:
            yield tuple(w[i] for i in range(14))
            return
        rows=[(set(range(k))-{w[v] for v in N[u] if v in w},u)
              for u in range(14) if u not in w]
        L,u=min(rows,key=lambda row:(len(row[0]),-len(N[row[1]]),row[1]))
        for c in sorted(L):
            w[u]=c
            yield from rec()
            del w[u]  # Delete the chosen vertex's assignment.
    return rec()

for d,p in zip(json.loads(Path(__file__).with_name('graphs.json').read_text()),
               [(33,34),(33,33)],strict=True):
    E=shape(d['adjacent'])
    assert d['n']==14 and d['alias']==12 and d['twins']==[7,13]
    assert len(d['edges'])==len(E) and {edge(*x) for x in d['edges']}==E
    P=verify_pages(d)
    assert P[0]|P[1]==E and tuple(map(len,P))==p
    W=d['word9']
    assert set(W)==set(range(9)) and all(W[u]!=W[v] for u,v in E)
    assert next(words(E,8),None) is None
    all9=list(words(E,9))
    assert all9 and all(w[12] not in (w[7],w[13]) for w in all9)
    assert any(w[7]==w[13] for w in all9)==(not d['adjacent'])
    print(f'14/{len(E)} with sheets {p}: exact nine, two pivot vetoes in every nine-word, {len(all9)} hub-normalised words')
