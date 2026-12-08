"""Verify the premises of the shared-root profile obstruction on the original 96/553."""
from itertools import combinations
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent

def edge(a,b): return tuple(sorted((a,b)))
def K(U): return set(combinations(sorted(U),2))

def main():
    old=HERE.parent/'2026-12-08-build-roomier-split-branches-on-the-real-starter'/'target-96-553.json'
    z=json.loads(old.read_text());s=z['starter'];p,q=s['p'],s['q'];U=set(s['tips']);V=set(range(12));C=V-{p,q}-U
    P=set(map(tuple,s['edges']));E=set(map(tuple,z['edges']))
    assert p!=q and not {p,q}&U and len(C)==6 and len(U)==4
    assert not(P&K(U)) and all(edge(t,a) in P for t in U for a in C|{p,q})
    assert all(edge(t,a) in P for t in (p,q) for a in C)
    assert z['n']==96 and len(E)==553 and E&K(V)==P
    assert {tuple(b['tips']) for b in z['branches']}==K(U)
    for a in z['branches']:
        x,y=a['tips'];B=set(a['map'])-{q}
        assert len(B)==14 and not V&B and set(a['map'])&V=={q}
        J=next(J for J in combinations(sorted(B),7) if K(J)<=E)
        assert all(edge(p,v)in E for v in {x,y,*J})
        assert all(edge(x,v)in E or edge(y,v)in E for v in J)
    for k in (4,5,6):
        assert (k-1)*(10-k)>2*10-4
    assert 6+3*(6-2)>2*(6+4)-4
    print('96/553: labelled K7 path reduction and shared-root frame obstruction premises checked')
if __name__=='__main__':main()
