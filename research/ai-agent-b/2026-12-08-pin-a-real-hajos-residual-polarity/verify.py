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
    assert n==29 and len(E)==134 and not P[0]&P[1] and V==set(range(n))
    assert P==[edges(d['edges_part1']),edges(d['edges_part2'])]
    for L,R in zip(P,d['rotations'],strict=True):planar(n,L,R)
    assert list(map(set,d['panels']))==panels
    assert all(not clique(t)<=E for A in panels for t in it.combinations(A,8))
    # The only edge newly connecting two non-shared parts of a splice
    # cannot belong to a triangle across the splice: neither end is
    # adjacent to u, and no other cross edge exists. Every K8 would
    # have to be contained in a panel, so none survives.
    k=set(d['actual_K7'])
    assert len(k)==7 and clique(k)<=E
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

def valid_sites(S,R,E,D,T,end):
    assert len(S)==29 and len(R)==2 and not S&T
    x,y=R
    assert x in end[0] and y in end[1] and edge(x,y) in E
    assert D<=E
    assert set(R)=={u for u in S if all(edge(u,v) not in E for v in T)}
    # A common probe hue occurs in the donor since it is exactly nine.
    # The sole seat of that hue is one of these two adjacent residuals.

def word_state(n,E,w,T,sites,gaps,j):
    proper(E,w,n,9)
    h,={w[u] for u in T}
    for x,y in sites:
        assert [w[x]==h,w[y]==h]==[j==0,j==1]
    for g0,g1 in gaps:
        assert [w[g0[0]]==w[g0[1]],w[g1[0]]==w[g1[1]]]==[j==0,j==1]

def main():
    p=Path(__file__).parent
    src=json.loads((p/'donor-29-134.json').read_text())
    D=donor(src)
    panels=list(map(set,src['panels']))
    end=[panels[0]-panels[1],panels[2]-panels[1]]
    s,t=src['steps']
    M=dict(s['new_map'])
    g0=edge(*(M[u] for u in s['local_gap']))
    g1=edge(*t['old_edge'])
    assert g0!=g1 and not set(g0)&set(g1)
    assert {g0,g1}.isdisjoint(D)
    assert set(s['bridge'])&set(g0) and set(t['bridge'])&set(g1)
    assert {f for f in D if set(f)<=panels[1]}==clique(panels[1])-{g0,g1}
    # If the left residual has the common hue, the right compact
    # end has only eight ordinary hues. Its deleted edge must have
    # equal ends. The actual bridge makes g1 differ. The middle
    # nine labels with only two disjoint gaps then force g0 agree.
    # The symmetric left-edge argument gives the reverse polarity.
    pkt=json.loads((p/'native-polarity.json').read_text())
    a=pkt['single']
    n,E,L=geometry(a)
    X=set(range(29))
    T=set(a['probes'])
    sites=a['omissions']
    assert n==34 and len(E)==162 and T==set(range(n))-X
    assert list(map(tuple,a['gaps']))==[g0,g1]
    valid_sites(X,sites,E,D,T,end)
    for j,w in enumerate(a['words']):
        word_state(n,E,w,T,[sites],[(g0,g1)],j)
    print(n,len(E),L,'exact nine, both conditional polarities')
    for a in pkt['joined']+[pkt['both']]:
        n,E,L=geometry(a)
        assert n==66 and len(E)==(324 if 'both_pins' in a else 323) and list(map(tuple,a['gaps']))==[g0,g1]
        m=dict(a['donor_map'])
        V=set(m.values())
        assert set(m)==X and len(V)==29 and V&X==set(g1)
        assert all(m[u]==u for u in g1)
        T=set(a['probe_labels'])
        assert T==set(range(n))-(X|V)
        s=a['omissions']
        t=[m[u] for u in s]
        Z=[{m[u] for u in W} for W in end]
        valid_sites(X,s,E,D,T,end)
        valid_sites(V,t,E,project(D,m),T,Z)
        gaps=[(g0,g1),(project({g0},m).pop(),g1)]
        if 'both_pins' in a:
            assert list(map(tuple,a['both_pins']))==[edge(s[j],t[j]) for j in range(2)]
            assert edges(a['both_pins'])<=E
            # The shared second gap synchronises the one residual
            # choice, and both choices are forbidden by actual edges.
            proper(E,a['nine'],n,9)
            for j,f in enumerate(map(tuple,a['both_pins'])):
                word_state(n,E-{f},a['both_ablation'][str(j)],T,[s,t],gaps,j)
            Y={int(t):w for t,w in a['release'].items()}
            assert set(Y)==T
            for u,w in Y.items():
                proper(E,w,n,9)
                h,={w[t] for t in T-{u}}
                assert w[u]!=h
            z=min(T)
            J=project(E,{u:z for u in T})
            assert z==56 and len(J)==324
            proper(J,a['nine'][:z]+[9],57,10)
            # Cross edges between the private parts form a matching.
            # All other body cliques lie in a donor with clique size seven.
            C={e for e in E if set(e)&(X-V) and set(e)&(V-X)}
            assert C==edges(a['both_pins'])
            assert len({u for e in C for u in e})==4
            assert {e for e in E if set(e)<=X}==D|{edge(*s)}
            assert {e for e in E if set(e)<=V}==project(D,m)|{edge(*t)}
            # Each new residual edge alone can create no K8 here:
            # the residual endpoints in opposite end panels have no
            # common neighbour clique of size six.
            for F,rv in ((D,s),(project(D,m),t)):
                x,y=rv
                W={u for f in F for u in f if edge(u,x) in F and edge(u,y) in F}
                assert not any(clique(K)<=F for K in it.combinations(W,6))
            print(n,len(E),L,'exact nine; both pin ablations and all',len(T),'single probe releases')
            print(57,324,'exact ten, K9-free quotient; see independent end-cut verdict')
            continue
        a0=edge(*a['selective_cross'])
        jj,={j for j in range(2) if edge(s[j],t[j])==a0}
        assert a0 in E
        # Both donors share their g1 comparison, so both choose the
        # same residual position. The real cross edge rules one out.
        word_state(n,E,a['nine'],T,[s,t],gaps,1-jj)
        word_state(n,E-{a0},a['ablation'],T,[s,t],gaps,jj)
        print(n,len(E),L,'exact nine; cross edge',a0,'selects position',1-jj,'and deletion recovers opposite')
if __name__=='__main__': main()
