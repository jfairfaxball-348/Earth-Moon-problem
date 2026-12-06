"""The star certificate scope is exactly the 21 cooperative-only six transfers and the reference."""
import argparse,gzip,itertools,json
from pathlib import Path
def read(p):return json.loads(gzip.decompress(Path(p).read_bytes()))
def main():
    p=argparse.ArgumentParser();p.add_argument('selected');p.add_argument('fifth');p.add_argument('sixth');a=p.parse_args()
    z=read(a.selected);t=read(a.fifth);f=read(a.sixth)
    assert t['state']==f['state']=='complete' and len(z['rows'])==22 and not z['rows'][0]['moves']
    P=[{tuple(e) for e in z['root'][f'edges_part{i}']} for i in (1,2)]
    assert len(P[0]|P[1])==193 and not P[0]&P[1]
    E=sorted(P[0]|P[1]);I={e:i for i,e in enumerate(E)}
    T={tuple(x) for x in t['feasible_moves']};F={tuple(x) for x in f['feasible_moves']}
    assert len(T)==17495 and len(F)==57864
    U={q for q in F if not any(x in T for x in itertools.combinations(q,5))}
    X=set()
    for r in z['rows'][1:]:
        assert len(r['moves'])==6
        for j,e in r['moves']:assert tuple(e) in P[j]
        q=tuple(sorted(I[tuple(e)] for j,e in r['moves']))
        assert q in F and q not in X;X.add(q)
    assert U==X and len(U)==21
    print('all 21 cooperative-only six-transfer assignments, plus old reference control')
if __name__=='__main__':main()
