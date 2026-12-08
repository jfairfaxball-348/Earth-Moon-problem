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

def geometry(a):
    n=a['n']
    E=edges(a['edges'])
    X,Y=map(edges,a['pages'])
    assert len(a['edges'])==len(E)
    assert X|Y==E and not X&Y and all(0<=u<v<n for u,v in E)
    for F,R in zip((X,Y),a['rotations'],strict=True): planar(n,F,R)
    assert len(set(a['K8']))==8 and clique(a['K8'])<=E
    return E

def actual_words(a,E,excluded):
    n=a['n']
    G=a['groups']
    V={''.join(v) for v in it.product('01',repeat=len(G)) if not excluded(''.join(v))}
    def proper(w,k):
        assert len(w)==n and set(w)<=set(range(k))
        assert all(w[u]!=w[v] for u,v in E)
    proper(a['eight'],8)
    assert set(a['positive_masks'])==V
    for s,w in a['positive_masks'].items():
        proper(w,9)
        assert s==''.join(str(int(len({w[u] for u in p})==1)) for p in G)
    print(n,len(E),list(map(len,a['pages'])),len(V),'of',2**len(G),'exact nine-colour masks')

def prep_wing(w,E):
    W=edges(w['real_edges'])
    V=set(w['donor'])
    G=w['groups']
    assert len(V)==16 and W<=E and not V.intersection(it.chain.from_iterable(G))
    assert len(set(it.chain.from_iterable(G)))==sum(map(len,G))
    D={f for f in W if set(f)<=V}
    # Every donor colour covers at most two seats. For an activated group,
    # its common colour may only use vertices in that group's omission set.
    assert all(clique(T)&D for T in it.combinations(V,3))
    O=[{v for v in V if all(edge(v,t) not in W for t in g)} for g in G]
    assert all(clique(S)<=D for S in O)
    return V,G,D,O

def prove_selective(w,E,G,T):
    _,Z,_,O=prep_wing(w,E)
    assert len(Z)==3 and not O[2]&(O[0]|O[1])
    assert {frozenset(p) for p in Z}=={frozenset(p) for p in G[2:5]}
    assert frozenset(Z[2])!=frozenset(G[2])
    U=next(p for p in Z[:2] if frozenset(p)!=frozenset(G[2]))
    # With all three groups active but the first two hues different, their
    # three named hues cover <=3 donor seats, or (if the third repeats)
    # the repeated hue covers zero and the other just one. Either way
    # nine hues cover at most 15 of the 16 donor seats.
    L=edge(*w['veto'])
    assert set(U).isdisjoint(T)
    assert L in E and set(L)&set(U) and set(L)&set(T)

def prove_same(w,E,seam,last):
    V,Z,D,O=prep_wing(w,E)
    assert len(Z)==2 and set(Z[0])<=set(seam) and set(Z[1])==set(last)
    @functools.lru_cache(None)
    def pairs(L):
        if not L: return True
        u,*R=L
        return any(edge(u,v) not in D and pairs(tuple(x for x in R if x!=v)) for v in R)
    assert all(not pairs(tuple(sorted(V-{u,v}))) for u,v in it.product(*O) if u!=v)
    # With distinct active hues, those two hues must cover one donor seat
    # each and all seven other hues must cover two. The matching replay
    # excludes every possibility. Equal hues contradict the native edge.
    assert clique(seam).isdisjoint(E) and any(edge(u,v) in E for u in seam for v in last)

def main():
    a=json.loads((Path(__file__).with_name('integrated-relays.json')).read_text())
    H=edges(a['host_edges'])
    A=edges(a['host_inputs'])
    T=a['host_triple']
    assert len(H)==93 and T==[3,11,17] and A=={(1,6),(7,18)}
    I=list(map(set,it.combinations(range(19),3)))
    for f in clique(T):
        assert all(clique(s)&(H|A|{f}) for s in I)
    # Once both real input pairs differ, any difference within the triple
    # would limit all independent classes to size two, hence <=18 seats.
    for tag,g in a['boards'].items():
        E=geometry(g)
        G=g['groups']
        assert edges(G[:2])==A
        def host_subgraph():
            P=project({f for f in E if max(f)<=19},{19:3})
            assert H<=P
            assert 3 in G[2] and 19 in G[2]
        if tag=='split':
            host_subgraph()
            v=edge(*g['split_veto'])
            assert v in E and set(project({v},{19:3}).pop())<=set(T)
            actual_words(g,E,lambda s:s=='001')
        elif tag in ('mixed','older'):
            host_subgraph()
            short=G[:]
            if tag=='older':
                assert G[2]==[3,19,39,57]
                short=[*G[:2],G[2][:-1],*G[3:5]]
                prove_same(g['same'],E,G[2],G[5])
            prove_selective(g['selective'],E,short,T)
            actual_words(g,E,lambda s:s[:5]=='00111' or len(s)==6 and s[2]==s[5]=='1')
        else:
            assert tag in ('forced40','forced58') and G[2][:3]==[3,19,39]
            W=set(g['conditional_clique'])
            assert len(W)==10 and clique(W)<=collapse(E|{(7,18)},[G[2]])
            # Equal seam plus unequal B would colour the indicated K10.
            if tag=='forced58': prove_same(g['same'],E,G[2],G[5])
            actual_words(g,E,lambda s:s[2]=='1' and (s[1]=='0' or len(s)==6 and s[5]=='1'))

if __name__=='__main__': main()
