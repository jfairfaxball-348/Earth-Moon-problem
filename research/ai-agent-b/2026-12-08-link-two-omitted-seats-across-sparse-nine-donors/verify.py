"""Independently replay five actual boards and exact colour-mask tables."""
import functools
import itertools as it
import json
from pathlib import Path

def edge(u,v): return (min(u,v), max(u,v))
def edges(items): return {edge(*e) for e in items}
def clique(V): return set(it.combinations(sorted(V),2))
def project(F,m): return {edge(m.get(u,u),m.get(v,v)) for u,v in F}
def collapse(F,groups):
    m={v:g[0] for g in groups for v in g}
    return project(F,m)

def planar(n,F,rotation):
    assert len(rotation)==n
    darts={(u,v) for u,adj in enumerate(rotation) for v in adj}
    assert len(darts)==sum(map(len,rotation))
    assert all(u!=v and (v,u) in darts for u,v in darts)
    assert {edge(u,v) for u,v in darts}==F
    components=set(range(n))
    while components:
        root=components.pop()
        queue=[root]
        for u in queue:
            for v in rotation[u]:
                if v in components:
                    components.remove(v)
                    queue.append(v)
        pending={(u,v) for u in queue for v in rotation[u]}
        m=len(pending)//2
        f=int(m==0)
        while pending:
            first=min(pending)
            u,v=first
            while (u,v) in pending:
                pending.remove((u,v))
                L=rotation[v]
                u,v=v,L[(L.index(u)+1)%len(L)]
            assert (u,v)==first
            f+=1
        assert len(queue)-m+f==2

def proper(E,w,n,k):
    assert len(w)==n and set(w)<=set(range(k))
    assert all(w[u]!=w[v] for u,v in E)

def donor(s):
    # Recover the base as a Hajós join of K6+C5 and K9, with one
    # removed edge from each and one actual bridge joining loose ends.
    b=s['base']
    E=edges(b['edges_part1'])|edges(b['edges_part2'])
    V=set(range(11))
    Z=set(b['k9_lobe'])
    h=b['hinge']
    x=edge(*b['deleted_q_edge'])
    y=edge(*b['deleted_k9_edge'])
    assert V&Z=={h} and V|Z==set(range(19)) and len(Z)==9
    assert h in x and h in y and set(x)<=V and set(y)<=Z
    assert x not in E and y not in E
    z=tuple(sorted(set(x+y)-{h}))
    assert z==edge(*b['literal_bridge'])
    C={f for f in E if set(f)<=V}|{x}
    gaps=clique(V)-C
    p={u for f in gaps for u in f}
    assert len(p)==len(gaps)==5
    assert all(sum(u in f for f in gaps)==2 for u in p)
    assert E==(C-{x})|(clique(Z)-{y})|{z}
    # The missing edges are a C5 on five labels, whose complement
    # again needs three colours, and the other six are universal.
    current=set(range(19))
    for step in s['steps']:
        u,v=step['anchor'],step['detached']
        m=dict(enumerate(step['local_map']))
        assert set(m)==set(range(9)) and len(set(m.values()))==9
        assert set(m.values())&current=={u}
        f=edge(*step['local_deleted_k9_edge'])
        x,y=project({f},m).pop()
        assert u in (x,y)
        loose=y if x==u else x
        J=set.union(*map(edges,step['new_donor_source_pages']))
        assert J==clique(range(9))-{f}
        old=edge(*step['deleted_edge'])
        new=edge(*step['new_bridge'])
        assert old==edge(u,v) and old in E and new==edge(v,loose)
        current.update(m.values())
        E=(E-{old})|project(J,m)|{new}
    assert current==set(range(s['n'])) and s['n']==27 and len(E)==120
    assert E==edges(s['edges_part1'])|edges(s['edges_part2'])
    proper(E,s['colouring9'],27,9)
    # For any attempted eight-word, each deleted edge equates its
    # endpoints in its own lobe. The new bridge refutes those equalities.
    return E

def main():
    root=Path(__file__).parent
    a=json.loads((root/'native-63-290.json').read_text())
    E=edges(a['edges'])
    n=a['n']
    P=[edges(a['edges_part1']),edges(a['edges_part2'])]
    assert n==63 and len(E)==290 and set.union(*P)==E and not P[0]&P[1]
    assert all(0<=u<v<n for u,v in E)
    for f,r in zip(P,a['rotations'],strict=True):
        planar(n,f,r)
    D=donor(json.loads((root/'source-27.json').read_text()))
    A,B=map(set,a['donors'])
    Q,R=map(set,a['probes'])
    m=dict(a['map'])
    assert len(m)==len(set(m.values())) and A==set(range(27))
    assert B=={m[u] for u in A} and D<=E and project(D,m)<=E
    assert len(A&B)==2 and len(Q&R)==1 and not (A|B)&(Q|R)
    assert (A|Q)&(B|R)==set(a['shared'])
    w,=Q&R
    assert any(edge(w,u) in E for u in A-B) and any(edge(w,u) in E for u in B-A)
    T=Q|R
    assert len(T)==11 and not clique(T)&E
    x=a['root']
    y=m[x]
    assert x in A-B and y in B-A
    cross=edge(*a['cross_edge'])
    assert cross==edge(x,y) and cross in E
    assert {u for u in A if all(edge(u,t) not in E for t in Q)}=={x}
    assert {u for u in B if all(edge(u,t) not in E for t in R)}=={y}
    # A common hue on all probes must occur somewhere in each nine-donor.
    # The corresponding partial neighbourhoods leave only x and y, which
    # are adjacent. No claim relies on a whole-graph SAT solver.
    proper(E,a['nine'],n,9)
    proper(E-{cross},a['ablation'],n,9)
    assert len({a['ablation'][t] for t in T})==1
    W={int(v):w for v,w in a['positive_releases'].items()}
    assert set(W)==T
    for v,w in W.items():
        proper(E,w,n,9)
        c,={w[u] for u in T-{v}}
        assert w[v]!=c
    # The hard fold is not an intended geometry repair: this actual
    # K9 is present in its quotient, even though the physical graph is native.
    m={u:27 for u in T}
    K={0,12,13,14,15,16,17,18,27}
    assert clique(K)<=project(E,m)
    print(n,len(E),list(map(len,P)),'exact rank nine;',len(T),'single-release controls and one edge ablation verified')

if __name__=='__main__': main()
