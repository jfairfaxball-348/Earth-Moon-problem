"""Check a local page-transfer neighbourhood with a Kuratowski branching rule."""
from argparse import ArgumentParser
from functools import lru_cache
import json
import networkx as nx

def planar(E):
    return nx.check_planarity(nx.Graph(sorted(E)))[0]

def partition_within(pages, budget, fixed=()):
    """Return transfers to a split, or None, for exact transfer radius <= budget."""
    fixed=frozenset(fixed)
    universe=pages[0]|pages[1]
    assert not pages[0]&pages[1] and fixed<=universe and budget>=0
    @lru_cache(None)
    def kernel(P):
        H=nx.algorithms.planarity.get_counterexample(nx.Graph(sorted(P)))
        return frozenset(tuple(sorted(e)) for e in H.edges())
    @lru_cache(None)
    def search(moved):
        Q=[p^moved for p in pages]
        bad=[q for q in Q if not planar(q)]
        if not bad:
            return tuple(sorted(moved))
        if len(moved)==budget:
            return None
        choices=min((kernel(frozenset(q))-fixed-moved for q in bad),key=len)
        for e in sorted(choices):
            t=search(moved|{e})
            if t is not None:
                return t
        return None
    return search(frozenset())

if __name__=='__main__':
    a=ArgumentParser(description=__doc__)
    a.add_argument('packet')
    a.add_argument('u',type=int)
    a.add_argument('v',type=int)
    a.add_argument('radius',type=int)
    s=a.parse_args()
    G=json.load(open(s.packet))
    assert 0<=s.u<G['n'] and 0<=s.v<G['n'] and s.u!=s.v
    P=[{tuple(sorted(e))for e in p}for p in G['pages']]
    E=P[0]|P[1]
    e=tuple(sorted((s.u,s.v)))
    assert e not in E and all(map(planar,P))
    for i in (0,1):
        R=[p.copy()for p in P]
        R[i].add(e)
        t=partition_within(R,s.radius,fixed=[e])
        if t is not None:
            Q=[p^set(t)for p in R]
            assert all(map(planar,Q)) and Q[0]|Q[1]==E|{e} and not Q[0]&Q[1]
        print(f'new edge on page {i}:',str(t) if t is not None else f'NO split within radius {s.radius}')
