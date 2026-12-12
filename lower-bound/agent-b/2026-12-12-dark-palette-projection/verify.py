"""Replay exact ninth-colour support tables without a colouring solver."""
from itertools import combinations,product
from pathlib import Path
from rotation_replay import edge,verify_pages
import json,gzip
D=json.loads(gzip.decompress(Path(__file__).with_name('proof-data.json.gz').read_bytes()))
def E(Q):return {edge(*e) for e in Q}
def K(V):return set(combinations(sorted(V),2))
def seed(H):
    G=K(range(11))-H;U=set(sum((list(e)for e in G),[]))
    assert H<=K(range(11)) and len(G)==len(U)==5
    assert all(sum(u in e for e in G)==2 for u in U)
    # Complement of a five-cycle on the rim is again a five-cycle.
def donor(s):
    P=E(s['base_pages'][0])|E(s['base_pages'][1]);V=set(range(11));seed(P)
    for d in s['steps']:
        Q=E(d['local_pages'][0])|E(d['local_pages'][1])
        a,b=d['local_gap'];q=edge(a,b);uv=edge(*d['old_edge'])
        assert uv in P and q not in Q
        if d['local_order']==9:assert Q|{q}==K(range(9))
        else:assert d['local_order']==11;seed(Q|{q})
        M=dict(d['new_map']);Z=set(M.values())
        assert set(M)==set(range(d['local_order'])) and len(M)==len(Z)
        x,=V&Z
        assert x in set(uv)&{M[a],M[b]}
        u,=set(uv)-{x};v,={M[a],M[b]}-{x}
        assert edge(u,v)==edge(*d['bridge'])
        P=(P-{uv})|{edge(M[a],M[b])for a,b in Q}|{edge(u,v)};V|=Z
        # Both deleted-edge endpoints would have to agree in any 8-word;
        # their displayed real Hajós bridge therefore prevents an 8-word.
    assert P==E(s['edges_part1'])|E(s['edges_part2']) and len(V)==29 and len(P)==134
    return P
old=donor(D['source'])
for i,g in D['graphs'].items():
    A,B=verify_pages(g);H=A|B
    X,Y=[{int(u):v for u,v in p.items()}for p in g['donor_maps']]
    assert set(X)==set(Y)==set(range(29))
    U,V=map(lambda p:set(p.values()),(X,Y));assert len(U)==len(V)==29 and U&V=={0}
    for m in (X,Y):assert {edge(m[a],m[b])for a,b in old}<=H
    cross={edge(a,b)for a,b in product(U-{0},V-{0})}
    assert len(cross&H)==1
    allowed={(0,)} | (cross-H)
    assert len(allowed)==784
    found=set()
    for w in g['classes']:
        I=tuple(w['sites']);q=w['word']
        assert I not in found and I in allowed;found.add(I)
        assert len(q)==g['n'] and set(q)==set(range(9))
        assert I==tuple(v for v,c in enumerate(q)if c==8)
        assert all(q[a]!=q[b]for a,b in H)
    assert found==allowed
    # Every ninth class either contains 0 or meets both actual donors,
    # so it contains one of these checked smaller classes.
    if 'one_native_aperture' in g:
        q=g['one_native_aperture'];Z=set.union(*verify_pages(q));p=q['n']-1
        S={u for u,v in Z if v==p};assert S==set(q['visible'])
        assert q['n']==g['n']+1 and Z-{edge(p,u)for u in S}==H
        left={I for I in allowed if not (set(I)&S)}
        assert left=={tuple(x)for x in q['exact_remaining_classes']}
        w=q['word9'];assert len(w)==q['n'] and set(w)==set(range(9)) and all(w[a]!=w[b]for a,b in Z)
        U0=U-{0}-S;V0=V-{0}-S
        if len(U0)>=3 and len(V0)>=3:
            K0={edge(a,b)for a,b in product(U0,V0)}
            # Pure deletion-pair blockers would need this whole biclique.
            assert (K0-H)=={I for I in left if len(I)==2}
            print(i,'actual native aperture',q['n'],len(Z),'one-root-dark biclique',len(U0),len(V0),'cap',4*(len(U0)+len(V0))-8)
    print(i,'exact minimal ninth-colour supports: one shared singleton and 783 cross-pairs')

# Genuine shared NONedge: different sides of the second Hajós splice export
# different boundary partitions if all removed sites lie on one side.
q=json.loads(Path(__file__).with_name('two-mark-control.json').read_text())
A,B=verify_pages(q);F=A|B;M=q['image'];ports={11,12}
assert q['n']==56 and len(F)==268 and set(q['interface'])==ports
assert {v for v in range(29) if v in set(M)}==ports
assert all(M[u]==u for u in ports)
assert F==old|{edge(M[u],M[v])for u,v in old}
w=q['word9'];assert len(w)==56 and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in F)
last=D['source']['steps'][-1]
assert edge(*last['old_edge'])==(11,12) and edge(*last['bridge'])==(11,21)
R=dict(last['new_map']);u,v=last['local_gap'];assert {R[u],R[v]}=={12,21}
right=set(R.values())-{12};left=set(range(29))-right-ports
assert right==set(q['local_eq_only']) and left==set(q['local_neq_only'])
assert (len(left),len(right))==(17,10)
for x,w in enumerate(q['word8_each_single_deletion']):
    assert len(w)==29 and {i for i,v in enumerate(w)if v==-1}=={x}
    assert all(-1<=v<=7 for v in w) and all(w[a]!=w[b]for a,b in old if x not in (a,b))
    if x not in ports:assert (w[11]==w[12])==(x in right)
# Off the two shared sites, a support must meet both donors. If it contains no
# same-type pair, its two intersections lie exclusively on opposite sides.
# In one copy the intact left source forces 11=12; in the other, the intact
# right source forces 12=21 and the real bridge forces 11!=12. Impossible.
# Every matching-type singleton from each part admits a word: permute the
# second word's first eight hues to line up the same partition of two ports.
supports={(p,)for p in ports}|{edge(u,M[v])for T in [left,right]for u,v in product(T,T)}
assert len(supports)==391
print('56/268 true two-mark overlap: exactly two singleton classes and 10²+17² compatible pairs.')
