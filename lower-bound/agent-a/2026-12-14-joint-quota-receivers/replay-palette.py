"""Verify a host's universal seven-colour palette obstruction by colourings alone."""
from itertools import combinations
import json
from pathlib import Path
import sys

def check(path):
    G=json.loads(path.read_text());n=G['n'];E=set(map(tuple,G['edges']));W=G['words']
    assert n==31 and len(E)==len(G['edges'])==148
    assert all(0<=u<v<n for u,v in E)
    assert all(len(w)==n and set(w)<=set(range(9))
               and all(w[u]!=w[v] for u,v in E) for w in W)
    N=[set() for _ in range(n)]
    for u,v in E:N[u].add(v);N[v].add(u)
    nonedges=set(combinations(range(n),2))-E
    assert all(any(w[u]==w[v] for w in W) for u,v in nonedges)
    def cliques(S,k):
        if not k:yield ();return
        while len(S)>=k:
            u=min(S);S.remove(u)
            for z in cliques(S&N[u],k-1):yield (u,)+z
    C=list(cliques(set(range(n)),7))
    assert len(C)==20
    for S in C:
        colours=[{w[u]for u in S} for w in W]
        for v in set(range(n))-set(S):
            assert any(w[v] not in Q for w,Q in zip(W,colours))
    print('verified',len(W),'nine-words;',len(nonedges),'nonedges and',len(C)*(n-7),'outsider-palette exclusions')
if __name__=='__main__':check(Path(sys.argv[1]))
