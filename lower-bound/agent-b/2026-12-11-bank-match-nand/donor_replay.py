from pathlib import Path
import itertools as it
import json
from rotation_replay import edge,verify_pages

def clique(A):return set(it.combinations(sorted(A),2))
def es(A):return {edge(*p)for p in A}
def word(n,w,E):
    assert len(w)==n and set(w)<=set(range(9)) and all(w[a]!=w[b]for a,b in E)
def dproof(s):
    E=es(s['base_pages'][0])|es(s['base_pages'][1]);V=set(range(11))
    def compact(E):
        U=clique(range(11))-E
        X={u for p in U for u in p}
        assert len(X)==len(U)==5 and all(sum(x in p for p in U)==2 for x in X)
    compact(E)
    for a in s['steps']:
        L=es(a['local_pages'][0])|es(a['local_pages'][1]);k=a['local_order'];q,r=a['local_gap'];u=tuple(a['old_edge'])
        assert u in E and edge(q,r)not in L
        if k==9:assert L|{edge(q,r)}==clique(range(9))
        else:assert k==11;compact(L|{edge(q,r)})
        M=dict(a['new_map']);S=set(M.values());v,=V&S
        assert len(M)==len(S)==k and v in u and v in (M[q],M[r])
        x,=set(u)-{v};y,={M[q],M[r]}-{v};g=edge(x,y)
        assert g==tuple(a['bridge'])
        E=(E-{u})|{edge(M[i],M[j])for i,j in L}|{g};V|=S
    # An eight-colouring of either edge-deleted summand would equate
    # the deleted endpoints. The new bridge contradicts both equalities.
    assert len(V)==29 and len(E)==134 and E==es(s['edges_part1'])|es(s['edges_part2'])
    word(29,s['colouring9'],E);return E
