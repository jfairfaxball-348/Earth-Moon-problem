"""Replay the palette witnesses for the exposed 19-label piece's peeling bound."""
import argparse,collections,gzip,itertools,json
from pathlib import Path
def main():
    p=argparse.ArgumentParser();p.add_argument('evidence',type=Path);p.add_argument('atlas',type=Path);a=p.parse_args()
    q=json.loads(a.evidence.read_text());z=json.loads(gzip.decompress(a.atlas.read_bytes()))
    r=q['side'];n=r['n'];E={tuple(e) for e in r['edges']};V=r['old_labels'];t=r['ports']
    U={tuple(e) for j in (1,2) for e in z['root'][f'edges_part{j}']}
    assert len(V)==n==19 and len(set(V))==19 and {V[x] for x in t}=={7,8}
    assert {tuple(sorted((V[u],V[v]))) for u,v in E}=={e for e in U if set(e)<=set(V)}
    assert len(E)==95 and tuple(sorted(t)) not in E
    def masks(p):
        assert len(p)==n and set(p)<=set(range(9))
        assert all(p[u]!=p[v] for u,v in E) and p[t[0]]!=p[t[1]]
        return tuple(sum(1<<j for j,w in enumerate(p) if w==v) for v in range(9))
    A=[masks(p) for p in q['single_apex_palettes']]
    F=[masks(p) for p in q['adjacent_pair_palettes']]
    assert A and F
    for I in itertools.combinations(range(n),11):
        W=sum(1<<u for u in I)
        assert any(any(S&W==0 for S in p) for p in A)
    # If a support of size eight contains any witnessed equal-colour
    # pair, one of the two adjacent apices has at least two choices.
    Q=set()
    for p in q['adjacent_pair_palettes']:
        Q.update((u,v) for u,v in itertools.combinations(range(n),2) if p[u]==p[v])
    for I in itertools.combinations(range(n),8):
        assert any(e in Q for e in itertools.combinations(I,2))
    print('checked all 11-contact and 8-contact supports with terminal-different palettes',len(A),len(F))
if __name__=='__main__':main()
