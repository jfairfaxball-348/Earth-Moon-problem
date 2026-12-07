"""Replay the scope and residual Euler count, independently of a planar search."""
import base64,gzip,itertools as it,json
from pathlib import Path
import networkx as nx
from check_lift import clique,pentagon_join,colour,drawing,replay,e

D=Path(__file__).resolve().parent
def raw(f):
    return json.loads(gzip.decompress(base64.b64decode(f.read_text())))

def residual(n,E,F,compacts,arcs):
    V=set(range(10));gaps=clique(V)-F
    seen=set()
    compact_new=set()
    for gap,guards,I in compacts:
        gap=tuple(gap);assert gap in gaps-seen
        seen.add(gap);I=set(I);U=I-set(range(10))
        assert len(U)==9 and not U&compact_new
        assert I&set(range(10))==set(guards)
        assert e(*guards) in F
        frame_vertices=set(gap)|set(guards)
        E0={f for f in E if set(f)<=U|frame_vertices and set(f)&U}
        assert len(E0)==58
        compact_new|=U
    U0=set(range(n))-V-compact_new
    G=nx.Graph(f for f in E if set(f)<=U0);G.add_nodes_from(U0)
    H={frozenset(x)for x in nx.connected_components(G)}
    assert len(H)==len(arcs)
    Gfull=nx.Graph(sorted(E))
    for gap,g in arcs:
        gap=tuple(gap);assert gap in gaps-seen
        seen.add(gap)
        Y=set(gap)|{g}
        B=[U for U in H if {v for u in U for v in Gfull[u] if v not in U}==Y]
        assert len(B)==1 and len(B[0])==10
        U=B[0];H.remove(U)
        assert {e(p,g)for p in gap}<=F
        E1={f for f in E if set(f)<=U|Y}
        assert len(E1)==62 and all(sum(e(p,u)in E1 for p in gap)==1 for u in U)
        pentagon_join({f for f in E1 if set(f)<=U|{g}})
    assert seen==gaps and not H
    W=V|compact_new
    E0={f for f in E if set(f)<=W}
    assert len(E0)==len(F)+58*len(compacts)
    got=len(E0)+len(arcs)
    if len(compacts)==1:
        assert 45-len(F)-len(arcs)==1
        print(n,len(E),'restoring arcs leaves K10 minus one edge')
    else:
        cap=6*len(W)-12
        assert got>cap
        print(n,len(E),'retained compact skeleton',len(W),got,'over cap',cap)

def from_b(z):
    q=z['target'];E={tuple(f)for f in q['edges']};F={tuple(f)for W in q['frame_pages']for f in W}
    comp=[];arcs=[]
    for t in q['tiles']:
        if t['kind']=='compact':
            comp.append((t['gaps'],t['guards'],set(t['map'])-set(t['gaps'])))
        else:
            arcs.append((t['gaps'],t['guard']))
    residual(q['n'],E,F,comp,arcs)

if __name__=='__main__':
    z=raw(D/'literal-167-target-and-193-lift.json.gz.b64')
    replay(z,167,193,3)
    small=raw(D/'literal-37-three-compact-prefix.json.gz.b64')
    W=drawing(37,[small['edges_part1'],small['edges_part2']]);assert sum(map(len,W))==203
    colour(37,set.union(*W),small['colouring9'],9)
    from_b(z)
    for N,m,r in [(49,279,55),(108,631,124)]:
        q=D.parent/'2026-12-07-shrink-the-long-switches-to-one-real-guard'/f'actual-one-guard-frame-{N}-{m}-at-{r}.json'
        from_b(json.loads(q.read_text()))
    a=raw(D/'A-example-127.json.gz.b64')
    P=drawing(a['physical_n'],a['pages']);J=a['map'];E={tuple(f)for f in a['edges']}
    assert len(E)==sum(map(len,P)) and {e(J[u],J[v])for W in P for u,v in W}==E
    colour(a['physical_n'],set.union(*P),a['nine'],9)
    colour(a['n'],E,a['ten'],10)
    residual(a['n'],E,{tuple(f)for f in a['frame']},a['compact'],
             [(t['gap'],t['guard'])for t in a['single_guard']])
