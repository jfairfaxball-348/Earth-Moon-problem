"""Literal old-palette and clique checks for the seven-label terminal proof."""
import argparse,itertools,json
from pathlib import Path

def main():
    p=argparse.ArgumentParser();p.add_argument('old_evidence');a=p.parse_args()
    q=json.loads(Path(a.old_evidence).read_text());g=q['root'];n=g['n'];T=tuple(g['ports']);E={tuple(x) for x in g['edges']}
    assert n==19 and len(E)==95 and T==(7,8) and T not in E
    A={tuple(z['pair']):z['palette'] for z in q['equalizations']}
    assert len(A)==len(q['equalizations'])==75 and A.keys()==set(itertools.combinations(range(n),2))-E-{T}
    for (u,v),c in A.items():
        assert len(c)==n and set(c)<=set(range(9)) and c[7]!=c[8]
        assert c[u]==c[v] and all(c[a]!=c[b] for a,b in E)
    U=E|{T}
    assert not any(all(x in U for x in itertools.combinations(Q,2)) for Q in itertools.combinations(range(n),9))
    # Block sizes for a 7-vertex Gallai tree with two edge-disjoint
    # connected triangle-free page restrictions: K4 or K5 only.
    B=[q for k in range(1,4) for q in itertools.combinations_with_replacement((4,5),k)
       if sum(t-1 for t in q)==6]
    assert B==[(4,4)]
    print('verified all 75 terminal-different nonedge equalizations, no K9 after adding 7–8, and only the two-K4 residual')
if __name__=='__main__':main()
