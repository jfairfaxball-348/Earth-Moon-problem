"""Literal inherited cap checks in the non-induced-cover apex lifts."""
from itertools import combinations
from pathlib import Path
import json
ROOT=Path(__file__).parent.parent/'2026-12-12-real-noninduced-hue-covers'
if not ROOT.exists():ROOT=Path(__file__).parent.parent/'noninduced_hue_covers_checkpoint'
def K(V):return set(combinations(sorted(V),2))
def edge(a,b):return tuple(sorted((a,b)))
def F(d):return {tuple(e)for p in d['pages']for e in p}
def proof():
    D=json.loads((ROOT/'joined-covers.json').read_text());S=D['source']
    E={tuple(f)for k in ('edges_part1','edges_part2')for f in S[k]}
    L=E&K(range(11));base={tuple(f)for row in S['base_pages']for f in row}
    assert len(L)==49 and L==base-{(0,2)}
    C={u for u in range(11)if sum(u in f for f in base)==10}
    V=set(range(11))-C;assert len(C)==6 and {0,2}<=C and len(V)==5
    A=L&K(V)
    assert len(A)==5 and all(sum(u in f for f in A)==2 for u in V)
    assert L==(K(C)-{(0,2)})|{edge(a,b)for a in C for b in V}|A
    d=D['thin'];E=F(d);N=d['n'];U=set(d['visible']);assert len(E)+len(U)==299 and N==53
    for R in d['old_maps']:
        G=[R[D['thin_donor_map'][u]]for u in range(11)]
        assert len(set(G))==11 and set(G)<=U
        assert {edge(G[a],G[b])for a,b in L}<=E
        print('54/299 exact cap copy',G,'all 11 adjacent to apex',N)
    C0=json.loads((ROOT/'compact-substitute.json').read_text());E0=F(C0);n=C0['n'];h=set(C0['real_hidden_edge'])
    assert L<=E0 and set(range(11)).isdisjoint(h) and len(E0)==145
    for J in (set(),{21,22},{21,24}):
        assert set(range(11)).isdisjoint(h|J)
        m=len(E0)+len(set(range(n))-(h|J))
        print('compact',n+1,m,'keeps full hereditary cap, extra holes',sorted(J))
if __name__=='__main__':proof()
