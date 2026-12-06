"""Verify that the selected four-transfer scope contains every cooperative set."""
import argparse,gzip,itertools,json
from pathlib import Path
def read(p):return json.loads(gzip.decompress(Path(p).read_bytes()))
def main():
    p=argparse.ArgumentParser();p.add_argument('selected');p.add_argument('fourth');p.add_argument('fifth');a=p.parse_args()
    z=read(a.selected);t=read(a.fourth);f=read(a.fifth)
    assert t['state']==f['state']=='complete' and len(z['rows'])==49 and not z['rows'][0]['moves']
    P=[{tuple(e) for e in z['root'][f'edges_part{i}']} for i in (1,2)]
    E=sorted(P[0]|P[1]);I={e:i for i,e in enumerate(E)}
    T={tuple(x) for x in t['feasible_moves']};F={tuple(x) for x in f['feasible_moves']}
    assert len(T)==4569 and len(F)==17495
    U={q for q in F if not any(x in T for x in itertools.combinations(q,4))}
    X=set()
    for r in z['rows'][1:]:
        assert len(r['moves'])==5
        for j,e in r['moves']:assert tuple(e) in P[j]
        q=tuple(sorted(I[tuple(e)] for j,e in r['moves']))
        assert q in F and q not in X;X.add(q)
    assert U<=X and len(U)==10 and len(X-U)==38
    print('all ten cooperative-only five-transfers and 38 other sampled feasible assignments')
if __name__=='__main__':main()
