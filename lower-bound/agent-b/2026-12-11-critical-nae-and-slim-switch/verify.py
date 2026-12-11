#!/usr/bin/env python3
"""Replay a native edge-critical NAE and remove one redundant singleton spoke."""
from pathlib import Path
from itertools import combinations
import json
from rotation_replay import verify_pages

body=list(range(17))
ports=(17,18,19)
port_pairs=tuple(combinations(ports,2))

def good(n,edges,w,k=9):
    assert len(w)==n and set(w)<=set(range(k)) and all(w[u]!=w[v]for u,v in edges)

def ordinary_pattern(w):
    return frozenset((u,v)for u,v in port_pairs if w[u]==w[v])

def check_switch(record,E,expected):
    unused=tuple(set(v for v in body if (v,x)not in E and (v,y)not in E)for x,y in port_pairs)
    assert unused==expected
    for D in unused:
        assert all(e in E for e in combinations(sorted(D),2))
    # An equal pair must use one of these old vertices; since the alpha-two
    # body has 17 sites, precisely one old class is a singleton.
    words=record['singleton_words']
    assert set(words)=={f'{x},{y},{v}' for (x,y),D in zip(port_pairs,unused)for v in D}
    for k,w in words.items():
        x,y,v=map(int,k.split(','))
        good(20,E,w)
        assert w[x]==w[y]==w[v] and [u for u in body if w[u]==w[v]]==[v]
    W={k:p[1] for k,p in record['port_words'].items() if p[0]==1}
    modes={ordinary_pattern(w) for w in W.values()}
    for w in W.values():good(20,E,w)
    assert modes=={frozenset()}|{frozenset((p,))for p in port_pairs}
    return list(map(len,unused))

def main():
    data=json.loads(Path(__file__).with_name('certificate.json').read_text())
    orig,donor,A,B=(data[t]for t in ('B_original','B_core','A_strengthened','B_trimmed_switch'))
    E=verify_pages(orig);D=verify_pages(donor)
    assert len(E)==101 and len(D)==84
    assert D=={(u,v)for u,v in E if u in body and v in body}
    assert all(any(e in D for e in combinations(S,2))for S in combinations(body,3))
    good(17,D,donor['word9'])
    # A 17-site alpha-two body cannot use eight, so all-equal is excluded
    # as long as every old vertex touches a port. No port pair is adjacent.
    spokes=E-D
    assert len(spokes)==17 and {u for u,v in spokes if v in ports}==set(body)
    good(20,E,orig['word9'])
    got={tuple(e):w for e,w in donor['edge_deletion_words']}
    assert set(got)==D
    for e,w in got.items():
        good(20,E-{e},w+[8,8,8]);assert set(w)<=set(range(8))
    for u,v in spokes:
        f=next(e for e in D if u in e)
        w=got[f][:]+[8,8,8];w[u]=8
        good(20,E-{(u,v)},w)
    print('B: proper monochromatic-port words after each of the 101 possible edge deletions')
    Ea=verify_pages(A);Eb=verify_pages(B)
    assert Ea-E=={(1,19),(2,17),(5,18)} and E<=Ea
    assert Eb==Ea-{(5,18)}
    base=(set((7,8,10,12,13,14)),set((0,3,4,6,11)),set((9,15,16)))
    trimmed=(base[0],base[1],base[2]|{5})
    print('A switch exact lists',check_switch(A,Ea,base))
    print('B thinner switch exact lists',check_switch(B,Eb,trimmed))
    for e,p,s,w in data['A_spoke_deletion_witnesses']:
        good(20,Ea-{tuple(e)},w)
        assert all(w[u]==w[p[0]]for u in p+s) and len(s)==2 and set(s)<=set(body)
    assert {tuple(q[0])for q in data['A_spoke_deletion_witnesses']}=={(1,19),(2,17)}
if __name__=='__main__':main()
