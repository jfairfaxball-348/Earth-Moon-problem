"""Report fixed-drawing face slack after replaying the source rotations."""
import collections,gzip,importlib.util,json,sys
from pathlib import Path
def main():
    p=Path(sys.argv[1])
    source=Path(__file__).resolve().parent.parent/'2026-12-06-odd-cycle-face-occupancy'/'check.py'
    spec=importlib.util.spec_from_file_location('checked_face_rotations',source)
    check=importlib.util.module_from_spec(spec);spec.loader.exec_module(check)
    z=json.loads(gzip.decompress(p.read_bytes()));n=z['root']['n']
    P=[{tuple(e) for e in z['root'][f'edges_part{j}']} for j in (1,2)]
    U=P[0]|P[1];assert n==38 and not P[0]&P[1] and len(U)==193
    s=6*n-12-len(U);assert s==23
    C=collections.Counter();ids=set()
    for r in z['rotations']:
        assert r['id'] not in ids;ids.add(r['id'])
        L=[Q.copy() for Q in P]
        for j,e in r['moves']:
            e=tuple(e);L[j].remove(e);L[1-j].add(e)
        assert not L[0]&L[1] and L[0]|L[1]==U
        for E,F in zip(L,r['faces'],strict=True):check.check_rotation(n,E,F)
        h=sum(len(f)>3 for G in r['faces'] for f in G)
        C[s-h]+=1
    assert ids==set(range(163)) and C=={7:14,8:71,9:67,10:11}
    print('kernel size cap / fixed drawings:',sorted(C.items()))
if __name__=='__main__':main()
