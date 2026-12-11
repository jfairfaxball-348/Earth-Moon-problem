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

def kuratowski(S):
    E=set(S)
    while True:
        V={u for g in E for u in g}
        d=next((u for u in V if sum(u in g for g in E)==2),None)
        if d is None:break
        A=[p for p in E if d in p];g=tuple(sorted(set(A[0]+A[1])-{d}))
        assert len(g)==2 and g not in E
        E=(E-set(A))|{g}
    V={u for g in E for u in g}
    if len(V)==5:
        assert E==set(it.combinations(sorted(V),2))
    else:
        assert len(V)==6
        a=min(V);S={v for g in E if a in g for v in g if v!=a}
        assert len(S)==3 and E=={edge(a,b)for a,b in it.product(S,V-S)}

def assembly(data):
    d=data['double_demand'];H=verify_pages(d);n=d['n'];N=d['core_n'];r=tuple(d['reserve'])
    assert (n,len(H),N)==(68,333,14) and r in H
    w=d['rank9_before'];v=d['word9'];assert len(w)==len(v)==n and set(w)==set(v)==set(range(9))
    assert w[r[0]]==w[r[1]] and all(w[u]!=w[v]for u,v in H-{r}) and all(v[a]!=v[b]for a,b in H)
    old=data['source'];E=edges(old['edges_part1'])|edges(old['edges_part2'])
    P=[edges(p)for p in d['core_pages']];B=set.union(*P);C=B.copy();Z=set(range(N))
    Q=[edges(p)for p in d['pages']]
    assert not P[0]&P[1] and [p&{e for e in H if max(e)<N}for p in Q]==P
    for a in d['grafts']:
        J={int(u):v for u,v in a['map'].items()}
        assert len(J)==len(set(J.values()))==29 and set(J.values())&Z==set(a['port'])
        Z|=set(J.values());C|={edge(J[u],J[v])for u,v in E}
        u,v=a['seam'];x,y=a['port'];h=a['owner'];assert [J[u],J[v]]==[x,y] and edge(u,v)in E
        p=edge(x,y);assert p in P[h] and p not in P[1-h]
        F=edges(a['opposite_kuratowski']);assert F<=P[1-h]|{p}
        kuratowski(F)
        used={edge(J[u],J[v])for u,v in E if edge(J[u],J[v])in Q[1-h]}
        assert not any(x in g for g in used) or not any(y in g for g in used)
    assert C==H and Z==set(range(n))
    R=set(d['rim']);Q=set(d['bank']);F=set(d['foreign']);t=d['old_cap']
    assert len(R)==5 and len(Q)==4 and len(F)==3
    assert set(it.combinations(sorted(R),2))|set(it.combinations(sorted(Q),2))<=B
    assert {edge(u,v)for u,v in it.product(R-F,Q)}<B
    assert {edge(t,u)for u in R|Q}<=B
    halves=[]
    for m in d['monitors']:
        W=set(m['requires_hit_at']);G=set(m['group']);S=R|W|{t}
        assert len(W)==len(G)==2 and S==set(m['support'])
        assert {e for e in H if set(e)&G}=={edge(a,b)for a,b in it.product(G,S)}|set(it.combinations(sorted(G),2))
        halves.append(W)
    assert len(halves)==2 and not halves[0]&halves[1] and halves[0]|halves[1]==Q
    # Each observer pair has enough hues iff at least one foreign
    # appears in its own half. The two hits have distinct colours.
    print('68/333: two genuine noncofacial mounts; an actual foreign hit in each disjoint half.')

if __name__=='__main__':
    main()
    assembly(json.loads(Path(__file__).with_name('certificate.json').read_text()))
