#!/usr/bin/env python3
"""Standard-library replay of a complete one-way interface and its compositions."""
from itertools import combinations,product
from pathlib import Path
import json
from rotation_replay import verify_pages,edge

GAPS={(0,5),(1,6),(2,7)}
GHOST=(2,7)
IN=((0,5),(1,6))

def graph(p):
    return [set(map(tuple,x))for x in p]

def word(E,w,k,n):
    assert len(w)==n and all(type(c)==int and 0<=c<k for c in w)
    assert all(w[u]!=w[v]for u,v in E)

def inspect_socket(d):
    E=verify_pages(d)
    assert d['n']==10 and E==set(combinations(range(10),2))-GAPS
    assert GHOST in verify_pages(d['with_ghost']) and set.union(*graph(d['with_ghost']['pages']))==E|{GHOST}
    p=graph(d['pages']);q=graph(d['with_ghost']['pages'])
    assert q==[p[0]|{GHOST},p[1]] and all(7 not in e for e in p[1])
    # The only possible doubletons are the three disjoint gaps. Merging
    # any selected subset gives precisely 10 minus its size colour classes.
    # In particular, an assignment of prescribed distinct/equal hues to
    # vertices 2 and 7 is feasible iff at least one of the three pairs hits.
    for k in (7,8,9):
        for mode in range(4):
            for equality in (False,True):
                G=[[u,v]for j,(u,v)in enumerate(IN) if mode>>j&1]+([list(GHOST)] if equality else [])
                G+=[[v]for v in range(10) if not any(v in p for p in G)]
                q=[None]*10
                for i,S in enumerate(G):
                    for v in S:q[v]=i
                assert sum(1 for u,v in GAPS if q[u]==q[v])==mode.bit_count()+equality
                assert max(q)<k if 10-mode.bit_count()-equality<=k else max(q)>=k
                if max(q)<k:word(E,q,k,10)
    return E

def read_modes(d,w):
    return [sum((1<<j)for j,(u,v)in enumerate(IN) if w[A['map'][u]]==w[A['map'][v]])for A in d['modules']]

def inspect_comp(d,source,name):
    E=verify_pages(d);S=d['scaffold'];n=S['n'];shell=graph(S['pages']);ghost=graph(S['ghost_pages']);got=graph(d['pages'])
    assert verify_pages(dict(n=n,pages=S['ghost_pages'],rot=S['ghost_rot']))==set.union(*ghost)
    active=[p.copy()for p in shell];roots=[p.copy()for p in shell];used=set(range(n))
    for A in d['modules']:
        M=A['map'];g,t,j=A['guard'],A['out'],A['active']
        assert g!=t and (g,t)==(M[2],M[7]) and {g,t}<=set(range(n)) and j in (0,1)
        assert len(M)==len(set(M))==10 and set(M)&used=={g,t}
        used.update(M)
        roots[j].add(edge(g,t))
        for i,p in enumerate(graph(source['pages'])):
            active[j^i].update(edge(M[u],M[v]) for u,v in p)
    assert used==set(range(d['n'])) and roots==ghost and active==got
    for x in d['examples']:
        w=x['word'];word(E,w,9,d['n']);assert read_modes(d,w)==x['modes']
    word(E,d['word8'],8,d['n'])
    if name=='opposed':
        assert n==3 and shell==[{(0,1)},set()]
        assert [(a['guard'],a['out'])for a in d['modules']]==[(0,2),(1,2)]
        assert {tuple(x['modes'])for x in d['examples']}==set(product(range(4),repeat=2))-{(0,0)}
        # With seven colours every socket has all three gaps hit; t would
        # then have the distinct colours on both ends of the real guard edge.
    else:
        assert n==7 and set(combinations(range(4),2))<=E and (4,5) in E and (5,6) in E
        assert [(a['guard'],a['out'])for a in d['modules']]==list(product(range(4),range(4,7)))
        R=d['reserve'];e=tuple(R['edge']);w=R['word']
        assert e==(4,5) and w[4]==w[5]==w[0]
        word(E-{e},w,9,d['n']);assert read_modes(d,w)==R['modes']
        assert R['modes'][0]==R['modes'][1]==0
        # At a site all quiet arms must use the site's one colour. A real
        # edge of the reserve path forbids consecutive quiet choices at one guard.
    print(f"{name}: {d['n']}/{len(E)}, independently verified pages and exact eight")

def main():
    d=json.loads(Path(__file__).with_name('certificate.json').read_text())
    inspect_socket(d['source'])
    for name in ('opposed','four_guard_plate'):inspect_comp(d[name],d['source'],name)
    print('one-way 10/42 K8-free socket, guarded mode algebra, and all labelled rotations pass')
if __name__=='__main__':main()
