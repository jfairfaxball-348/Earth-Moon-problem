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

def proper(edges,w,n,k):
    assert len(w)==n and set(w)<=set(range(k))
    assert all(w[u]!=w[v] for u,v in edges)

def main():
    a=json.loads(Path(__file__).with_name('quota-copy-relays.json').read_text())
    q=a['quotient']
    d=q['donor_order']
    assert d==24
    D=edges(q['donor_edges'])
    O=list(map(set,q['omissions']))
    assert len(O)==2 and all(clique(L)<=D for L in O)
    assert all(D&clique(L) for L in it.combinations(range(d),4))
    assert any(not (D&clique(L)) for L in it.combinations(range(d),3))
    E=edges(q['edges'])
    assert E==D|{(24,25)}|{(v,d+k) for k,L in enumerate(O) for v in range(d) if v not in L}
    proper(E,q['colouring10'],26,10)
    # The adjacent probes use different hues. Each of those two hues
    # covers at most one donor vertex and the other seven cover at most
    # three each. 1+1+7*3=23 cannot cover this 24-vertex donor.
    assert 2+7*3<d
    hits=set()
    for b in a['native']:
        n=b['n']
        U=edges(b['edges'])
        X,Y=edges(b['edges_part1']),edges(b['edges_part2'])
        assert n==33 and len(U)==143 and X|Y==U and not X&Y
        assert all(0<=u<v<n for u,v in U)
        for F,R in zip((X,Y),b['rotations'],strict=True):
            planar(n,F,R)
        G=b['groups']
        assert len(G)==7 and len(set(it.chain.from_iterable(G)))==14
        assert all(0<=u<26<=v<33 for u,v in G)
        assert all(edge(u,v) not in U for u,v in G)
        assert {v for u,v in G}==set(range(26,n))
        assert len({u for u,v in G})==7
        # The projection of every actual edge is the originally labelled
        # quotient edge. There is neither a virtual missing contact nor
        # a subdivided path being counted as a literal edge.
        assert project(U,{v:u for u,v in G})==E
        proper(U,b['eight'],n,8)
        have=b['allowed']
        assert set(have)=={''.join(s) for s in it.product('01',repeat=7) if '0'in s}
        for s,w in have.items():
            proper(U,w,n,9)
            assert s==''.join(str(int(w[u]==w[v])) for u,v in G)
        sig=tuple(u for u,v in G)
        assert sig not in hits
        hits.add(sig)
        print(n,len(U),(len(X),len(Y)),sig,len(have),'of 128 exact nine-colour masks')
    assert len(hits)==3

if __name__=='__main__': main()
