"""Replay the full rank-nine donor with an isolated opposite-sheet endpoint."""
import itertools as it
import json
from pathlib import Path
from rotation_replay import verify_pages,edge

def edges(p):
    return {edge(*g)for g in p}

def clique(n):
    return set(it.combinations(range(n),2))

def compact(E):
    d=clique(11)-E;A={u for p in d for u in p}
    assert E<=clique(11) and len(d)==len(A)==5 and all(sum(u in p for p in d)==2 for u in A)
    # K6 joined to the complement of a five-cycle, itself a five-cycle.

def main():
    D=json.loads(Path(__file__).with_name('certificate.json').read_text());s=D['source']
    E=edges(s['base_pages'][0])|edges(s['base_pages'][1]);compact(E);V=set(range(11))
    for t in s['steps']:
        P=edges(t['local_pages'][0])|edges(t['local_pages'][1]);n=t['local_order']
        a,b=t['local_gap'];g=edge(a,b);p=edge(*t['old_edge'])
        assert p in E and g not in P
        if n==9:
            assert P|{g}==clique(9)
        else:
            assert n==11;compact(P|{g})
        T=dict(t['new_map']);U=set(T.values());assert set(T)==set(range(n)) and len(U)==n
        x,=U&V
        assert x in p and x in {T[a],T[b]}
        y,=set(p)-{x};z,={T[a],T[b]}-{x}
        assert edge(y,z)==tuple(t['bridge'])
        E=(E-{p})|{edge(T[u],T[v])for u,v in P}|{edge(y,z)};V|=U
        # Any proper eight-word would equate both ends of each deleted
        # edge. The bridge connects the two far ends, a contradiction.
    assert len(V)==29 and len(E)==134 and E==edges(s['edges_part1'])|edges(s['edges_part2'])
    w=s['colouring9'];assert len(w)==29 and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in E)
    for g in D['layouts']:
        assert verify_pages(g)==E and g['word9']==w
        a,b,h=g['certified_port']
        assert edge(a,b)in edges(g['pages'][h])
        p=edges(g['pages'][1-h])
        assert not any(a in f for f in p) or not any(b in f for f in p)
        print('full 29/134 rank-nine blade: one-way real port',(a,b),'owner',h,list(map(len,g['pages'])))
if __name__=='__main__':
    main()
