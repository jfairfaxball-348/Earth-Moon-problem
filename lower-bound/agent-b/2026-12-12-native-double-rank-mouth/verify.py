#!/usr/bin/env python3
"""Replay actual spherical rotations and chromatic claims; standard library only."""
from itertools import combinations
from pathlib import Path
import json
from rank_and_rotation import chart,donor,edge,sulanke

def independent_word(n,E,w,k):
    assert len(w)==n and all(0<=c<k for c in w)
    assert all(w[u]!=w[v] for u,v in E)

def small_body(E,V):
    M={u:i for i,u in enumerate(sorted(V))}
    R={edge(M[u],M[v])for u,v in E if u in V and v in V}
    assert len(V)==11 and len(R)==50
    sulanke(R)

def main():
    D=json.loads(Path(__file__).with_name('certificates.json').read_text())
    H=donor(D['donor'])
    # Cone obstruction, using the planar two-root seam lemma cited in the note.
    d=D['donor']
    assert len(d['steps'])==2
    assert [q['local_order']for q in d['steps']]==[9,11]
    assert [q['old_edge']for q in d['steps']]==[[0,2],[11,12]]
    assert [q['bridge']for q in d['steps']]==[[0,18],[11,21]]
    m=sum(map(len,d['base_pages']))
    assert m+11==61>6*12-12
    assert sum(map(len,d['steps'][1]['local_pages']))+1+11==61
    # donor() also independently verifies the base and restored local blocks;
    # the restored K9 block is an exact K9, hence so is a subgraph of its cone.
    for s in D['sparse_charts']:
        E=chart(s)
        a,b=s['unequal'];T=set(s['tips']);V=set(s['rank_core'])
        assert s['n']==32 and len(E)==164 and sorted(T)==[29,30,31]
        assert all(edge(x,y)not in E for x,y in combinations(T,2))
        assert E==H|{edge(12,21)}|{edge(x,y)for x,y in enumerate(s['palette_heads'])}
        assert edge(12,21)not in H and a!=b and {a,b}<=T
        small_body(E,V)
        # Equal named heads would exclude one hue from this entire 11-site rank-nine subbody.
        assert all(edge(u,a)in E or edge(u,b)in E for u in V)
        w=s['word9'];assert w[a]!=w[b]
        # The actual 12-site image under the fold has 61 edges, exceeding two planar
        # edge caps (60), independently of the old phase allocation.
        R=V|{a,b}
        f=lambda u:a if u==b else u
        assert len({edge(f(u),f(v))for u,v in E if u in R and v in R})==61
        print('32/164 native unequal nonadjacent heads;',a,b,'literal 12/61 folded core')
    for s in D['double_charts']:
        E=chart(s);n=s['n'];assert n==14
        V=set(s['body']);x,y,z=s['tips'];assert V|{x,y,z}==set(range(n))
        small_body(E,V)
        R={u for u in V if edge(u,x)in E}
        S=V-R
        assert {u for u in V if edge(u,y)in E}==S=={u for u in V if edge(u,z)in E}
        h=edge(y,z)
        assert E=={e for e in E if set(e)<=V}|{edge(x,u)for u in R}|{edge(y,u)for u in S}|{edge(z,u)for u in S}|{h}
        assert len(E)==51+len(R)+2*len(S)
        assert len({s['word9'][u]for u in (x,y,z)})==3
        w=s['word9'][:];w[z]=w[y];independent_word(n,E-{h},w,9)
        P=[{tuple(e)for e in p}-{h}for p in s['pages']]
        if 'passive_before'in s:
            assert sorted(s['passive_before'])==sorted((y,z))
            assert all(all(a not in e for e in p)for a,p in zip(s['passive_before'],P))
        if 'passive_phase' in s:
            i=s['passive_phase']; assert i in (0,1)
            assert not any({y,z}&set(e) for e in s['pages'][i])
            assert len(S)==2 and set(s['support'])==S and edge(*sorted(S)) in E
            rim={v for a,b in combinations(sorted(V),2) if (a,b) not in E for v in (a,b)}
            assert len(S&rim)==s['rim_supports']==1
            assert s['word9'][x] in {s['word9'][u] for u in S}
        # Each pair x,y or x,z sees the old rank-nine body, so neither can match.
        # The given all-distinct word and the copied y=z word realize exactly both
        # remaining equality patterns in the open graph.
        print('14/'+str(len(E)-1),'open double mouth, exact modes x|yz and x|y|z;',
            'held closure 14/'+str(len(E)), 'split',len(R),len(S),len(S))
if __name__=='__main__':main()
