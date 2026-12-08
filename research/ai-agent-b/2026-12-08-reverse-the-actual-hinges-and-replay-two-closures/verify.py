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

def compact(E):
    V=set(range(11))
    D=clique(V)-E
    T={u for f in D for u in f}
    assert len(T)==len(D)==5 and all(sum(u in f for f in D)==2 for u in T)
    # A simple 2-regular graph on five labels is C5. The complement
    # is again C5, joined here to six universal vertices. Rank is nine.

def component(E,r):
    Q=[r]
    S={r}
    for u in Q:
        for x,y in E:
            v=y if x==u else x if y==u else None
            if v is not None and v not in S:
                Q.append(v)
                S.add(v)
    return S

def donor(d):
    P=list(map(edges,d['base_pages']))
    compact(P[0]|P[1])
    V=set(range(11))
    panels=[V.copy()]
    for s in d['steps']:
        old=edge(*s['old_edge'])
        j=s['active_sheet']
        assert old in P[j] and old not in P[1-j]
        m=dict(s['new_map'])
        n=s['local_order']
        assert set(m)==set(range(n)) and len(set(m.values()))==n
        a,b=s['local_gap']
        gap=edge(a,b)
        Q=list(map(edges,s['local_pages']))
        assert not Q[0]&Q[1] and gap not in Q[0]|Q[1]
        if n==9:
            assert (Q[0]|Q[1]|{gap})==clique(range(9))
            assert len(set(s['next_bridge']))==2 and set(s['next_bridge']).isdisjoint(gap)
            f=edge(*s['next_bridge'])
            assert f in Q[0] and f[1] not in component(Q[0]-{f},f[0])
        else:
            assert n==11 and s['next_bridge'] is None
            compact(Q[0]|Q[1]|{gap})
        W=set(m.values())
        u,=W&V
        assert u in old and u in (m[a],m[b])
        v,=set(old)-{u}
        z,={m[a],m[b]}-{u}
        assert v not in W and edge(v,z)==edge(*s['bridge'])
        P[j].remove(old)
        assert v not in component(P[j],u)
        P=[P[i]|project(Q[i^s['phase']],m) for i in (0,1)]
        P[j].add(edge(v,z))
        V.update(W)
        panels.append(W)
        # Below nine hues, the missing old edge and missing new gap
        # must both have equal ends. The two equalities share u; the
        # new proper edge v-z contradicts the resulting equality.
    E=P[0]|P[1]
    n=d['n']
    assert n==21+8*(len(d['steps'])-1) and len(E)==99+35*(len(d['steps'])-1) and not P[0]&P[1] and V==set(range(n))
    assert P==[edges(d['edges_part1']),edges(d['edges_part2'])]
    for L,R in zip(P,d['rotations'],strict=True):planar(n,L,R)
    assert list(map(set,d['panels']))==panels
    assert all(not clique(t)<=E for A in panels for t in it.combinations(A,8))
    # The only edge newly connecting two non-shared parts of a splice
    # cannot belong to a triangle across the splice: neither end is
    # adjacent to u, and no other cross edge exists. Every K8 would
    # have to be contained in a panel, so none survives.
    assert any(clique(K)<=E for A in panels for K in it.combinations(A,7))
    proper(E,d['colouring9'],n,9)
    print(n,len(E),list(map(len,P)),'exact rank nine, clique number seven')
    return E

def geometry(a):
    n=a['n']
    E=edges(a['edges'])
    P=list(map(edges,[a['edges_part1'],a['edges_part2']]))
    assert not P[0]&P[1] and P[0]|P[1]==E and all(0<=u<v<n for u,v in E)
    for F,R in zip(P,a['rotations'],strict=True):
        planar(n,F,R)
    return n,E,list(map(len,P))

def data(d):
    E=donor(d)
    panels=list(map(set,d['panels']))
    steps=d['steps']
    assert len(panels)>=4 and len(steps)==len(panels)-1
    quiet=edge(*d['outgoing'])
    for F in map(edges,[d['edges_part1'],d['edges_part2']]):
        assert quiet[1] not in component(F,quiet[0])
    assert quiet==edge(*steps[-1]['old_edge'])
    incoming=[]
    outgoing=[]
    for k,A in enumerate(panels[1:-1],start=1):
        s,t=steps[k-1:k+1]
        m=dict(s['new_map'])
        u,v=s['local_gap']
        f=edge(m[u],m[v])
        z=edge(*t['old_edge'])
        assert clique(A)-E=={f,z}
        assert not set(f)&set(z)
        incoming.append(f)
        outgoing.append(z)
    assert edge(*d['incoming'])==incoming[0]
    assert quiet==outgoing[-1]
    assert not set(incoming[0])&set(quiet)
    # Under a common probe colour, every middle lobe has at most
    # eight ordinary hues, so at least one of its two gaps agrees.
    # A real bridge forbids agreement of the two comparisons touching
    # that bridge. If the left end lacks the common hue, its own old
    # gap agrees and turns the first incoming comparison off. The bit
    # propagates across the chain. If the right end lacks it, run the
    # same induction backward. Opposite ends give opposite polarities.
    return E,panels,incoming[0],outgoing[-1]

def max_clique_at_most(n,E,k):
    # Enumerate only ordered adjacent tuples; a clique of size k+1
    # necessarily has every prefix visited by this recursion.
    N=[set()for _ in range(n)]
    for u,v in E:
        N[u].add(v)
    def test(A,remaining):
        if remaining==0:return False
        if len(A)<remaining:return True
        return all(test(A&N[u],remaining-1) for u in A)
    return test(set(range(n)),k+1)

B=Path(__file__).resolve().parents[1]
def read(folder,f):
    return json.loads((B/folder/f).read_text())

def previous_closures():
    a=read('2026-12-08-close-the-quiet-comparison-ring-with-roomier-ends','native-ring.json')
    ds=read('2026-12-08-close-the-quiet-comparison-ring-with-roomier-ends','quiet-donors.json')
    E=edges(a['exact_target']['edges'])
    r=a['exact_target']['n']-1
    ends=[]
    for d,m in zip(ds,map(dict,a['maps']),strict=True):
        for i,j,st in [(0,1,0),(-1,-2,-1)]:
            A={m[u]for u in d['panels'][i]}|{r}
            M={m[u]for u in d['panels'][j]}|{r}
            assert len(A)==12 and len(M)==10
            h,=(A&M)-{r}
            x,y=(m[u]for u in d['steps'][st]['bridge'])
            if x in M:x,y=y,x
            assert r!=x and x in A-M and y in M-A
            assert len(E&clique(A))==58 and edge(x,y) in E and edge(h,y) not in E
            assert any(clique(Q)<=(E&clique(M))|{edge(h,y)} for Q in it.combinations(M,9))
            ends.append((A,h))
    pair=[(i,j,h)for i,(A,h) in enumerate(ends)for j,(C,k) in enumerate(ends)
          if i<j and h==k and A&C=={r,h} and edge(r,h)in E]
    assert len(pair)>=1
    # Each end needs at most 28 edges on its bridge sheet; with
    # 58 total the two sizes are exactly 28 and 30. Both pages are
    # connected (>27). The other cap supplies an exterior p-h path
    # on the page missing p-h. Adding p-h by contraction preserves
    # the cut on the 28-page, or exceeds the planar 30-page limit.
    print('154/870 nonbiplanar by shared-hinge cuts:',pair)

    target=read('2026-12-08-build-an-exact-ten-noncycle-quota-target','target-26-143.json')
    c=json.loads((B.parent/'ai-agent-c'/'2026-12-08-weighted-palette-capacity'/'relay-six.json').read_text())
    f=json.loads((Path(__file__).with_name('C-to-B-label-map.json')).read_text())
    assert sorted(f)==list(range(26))
    X=edges(target['edges'])
    Y={edge(c['map'][u],c['map'][v])for P in c['pages']for u,v in P}
    assert len(X)==len(Y)==143
    assert {edge(f[u],f[v])for u,v in Y}==X
    print('C weighted 26/143 is isomorphic to B’s previously closed 26/143')

def main():
    previous_closures()
    root=Path(__file__).parent
    a=json.loads((root/'ring.json').read_text())
    ds=json.loads((root/'donors.json').read_text())
    n,E,sizes=geometry(a)
    m0=min(a['probe_labels'])
    T=set(a['probe_labels'])
    assert T==set(range(m0,n))
    S=[]
    endcaps=[]
    entrance=[]
    exit=[]
    body=set()
    residuals=[]
    for d,m,uv in zip(ds,map(dict,a['maps']),a['real_private_residual_rectangles'],strict=True):
        F,P,inc,out=data(d)
        assert len(P)>=4 and set(m)==set(range(d['n'])) and len(set(m.values()))==d['n']
        entrance.append(project({inc},m).pop())
        exit.append(project({out},m).pop())
        S.append(set(m.values()))
        X,Y=map(set,uv)
        assert len(X)==len(Y)==2
        assert X<={m[u]for u in P[0]-P[1]} and Y<={m[u]for u in P[-1]-P[-2]}
        rect={edge(u,v)for u,v in it.product(X,Y)}
        assert rect<=E
        body|=project(F,m)|rect
        residuals.append(X|Y)
        endcaps.extend({m[u]for u in U}for U in [P[0],P[-1]])
    assert len(S)==3 and not set.intersection(*S)
    assert all(not (X&Y) for X,Y in it.combinations(endcaps,2))
    for i,R in enumerate(S):
        j=(i+1)%len(S)
        assert R&S[j]==set(exit[i])==set(entrance[j])
        assert not (R&S[j])&(residuals[i]|residuals[j])
    assert set.union(*S)==set(range(m0))
    assert body=={f for f in E if max(f)<m0}
    assert set.union(*residuals)=={u for u in range(m0) if all(edge(u,v) not in E for v in T)}
    assert not E&clique(T)
    Q=a['exact_target']
    J=edges(Q['edges'])
    assert n==160 and Q['n']==138 and len(E)==len(J)==784
    assert J==project(E,{u:m0 for u in T})
    assert all(len(J&clique(X|{m0}))==58 for X in endcaps)
    assert max_clique_at_most(138,J,8)
    proper(E,a['nine'],160,9)
    proper(J,Q['colouring10'],138,10)
    # Each rectangle confines a proposed common probe colour to one
    # end of its donor. The opposite end has only eight colours; the
    # actual bridges propagate the comparison to the other end.
    # Each donor flips the bit and the physical pair overlaps close
    # a three-cycle. A proper nine-word of the quotient cannot exist.
    print(n,len(E),sizes,'native exact nine; reversed ends share no body vertex')
    ends=[]
    middles=[]
    for d,m in zip(ds,map(dict,a['maps']),strict=True):
        P=[{m[u]for u in W}|{m0}for W in d['panels']]
        middles.extend(P[1:-1])
        for j,k,b in [(0,1,0),(-1,-2,-1)]:
            H=P[j]
            h,=(H&P[k])-{m0}
            x,y=(m[u]for u in d['steps'][b]['bridge'])
            if x in P[k]:x,y=y,x
            assert H&P[k]=={m0,h} and x in H-P[k] and y in P[k]-H
            assert edge(x,y) in J and edge(h,y) not in J
            assert any(clique(Y)<=(J&clique(P[k]))|{edge(h,y)}
                       for Y in it.combinations(P[k],9))
            ends.append((H,h))
    checks=[]
    for W in middles:
        H=J&clique(W)
        gap=clique(W)-H
        if not (len(W)==10 and len(H)==43 and len(gap)==2 and
                len(set(it.chain.from_iterable(gap)))==4 and
                all(edge(m0,u) in H for u in W-{m0})):
            continue
        for (L,h),(R,k) in it.combinations(ends,2):
            if L&R=={m0} and h!=k and W&L=={m0,h} and W&R=={m0,k}:
                checks.append((tuple(sorted(W)),edge(h,k)))
    assert len(checks)==6
    # Same ownership for the two apex-hinge edges: the opposite sheet
    # disconnects p,h,k in the middle, hence can have at most 18 edges.
    # Opposite ownership: compare the two components containing p.
    # Their exclusive sets contain h,k and have no cross edge in the
    # full middle. If h-k is present impossible; if it is a gap, the
    # gaps are disjoint and the exclusive sets must be {h} and {k}.
    # Since p is universal, all other vertices belong to both p
    # components. Each sheet then has an isolated label, so at most
    # 21+21 edges, short of 43.
    print(138,784,'exact ten, nonbiplanar by the two-end middle criterion;',len(checks),'literal footprints')

if __name__=='__main__':
    main()
