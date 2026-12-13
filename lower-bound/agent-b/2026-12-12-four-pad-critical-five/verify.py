#!/usr/bin/env python3
from itertools import combinations
from pathlib import Path
import json
from rotation_replay import edge, verify_pages

def clique(vertices):
    return {edge(a,b) for a,b in combinations(vertices,2)}

def sewn_output(t):
    last=list(range(4,9))
    body=clique(last)
    for i in range(t-1):
        x,y=last[-1],last[-2]
        k=9+4*i
        last=[x,*range(k,k+4)]
        body.remove(edge(x,y))
        body|=clique(last)-{edge(x,k)}
        body.add(edge(y,k))
    return body

for d,(t,n,m,p) in zip(
    json.loads(Path(__file__).with_name('graphs.json').read_text()),
    [(2,13,61,(32,29)),(3,17,86,(45,41))],strict=True):
    assert (d['sewing_count'],d['n'])==(t,n)
    pads=list(range(4))
    output=list(range(4,n))
    assert (d['pads'],d['output'])==(pads,output)
    body=sewn_output(t)
    E=clique(pads)|body|{(u,v) for u in pads for v in output}
    assert len(E)==m and len(d['edges'])==m and E=={edge(*f) for f in d['edges']}
    P=verify_pages(d)
    assert P[0]|P[1]==E and tuple(map(len,P))==p
    w=d['word9']
    assert len(w)==n and set(w)==set(range(9)) and all(w[u]!=w[v] for u,v in E)
    assert not any(clique(S)<=body for S in combinations(output,5))
    assert any(clique(S)<=body for S in combinations(output,4))
    print(f'{n}/{m}: spherical {p[0]}+{p[1]}, exact rank 9 by Hajós and explicit word, clique 8')
