"""The star certificate scope is exactly the 79 cooperative-only eight transfers and the reference."""
import argparse,gzip,hashlib,itertools,json,re
from pathlib import Path
def read(p):
    root=Path(p);z=json.loads(gzip.decompress(root.read_bytes()))
    if 'move_parts' in z:
        assert 'feasible_moves' not in z
        Q=[]
        for name,d,n in z['move_parts']:
            assert re.fullmatch(r'moves-[0-9]{2}\.json\.gz',name)
            b=(root.parent/name).read_bytes();assert hashlib.sha256(b).hexdigest()==d
            a=json.loads(gzip.decompress(b));assert len(a)==n;Q.extend(a)
        z['feasible_moves']=Q
    return z
def main():
    p=argparse.ArgumentParser();p.add_argument('selected');p.add_argument('seventh');p.add_argument('eighth');a=p.parse_args()
    z=read(a.selected);t=read(a.seventh);f=read(a.eighth)
    assert t['state']==f['state']=='complete' and len(z['rows'])==80 and not z['rows'][0]['moves']
    P=[{tuple(e) for e in z['root'][f'edges_part{i}']} for i in (1,2)]
    assert len(P[0]|P[1])==193 and not P[0]&P[1]
    E=sorted(P[0]|P[1]);I={e:i for i,e in enumerate(E)}
    T={tuple(x) for x in t['feasible_moves']};F={tuple(x) for x in f['feasible_moves']}
    assert len(T)==170977 and len(F)==462954
    U={q for q in F if not any(x in T for x in itertools.combinations(q,7))}
    X=set()
    for r in z['rows'][1:]:
        assert len(r['moves'])==8
        for j,e in r['moves']:assert tuple(e) in P[j]
        q=tuple(sorted(I[tuple(e)] for j,e in r['moves']))
        assert q in F and q not in X;X.add(q)
    assert U==X and len(U)==79
    print('all 79 cooperative-only eight-transfer assignments, plus old reference control')
if __name__=='__main__':main()
