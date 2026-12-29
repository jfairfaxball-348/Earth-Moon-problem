"""List rigidity of Catlin with one vertex fixed; uses original exact modular cap evaluation.
A nonzero truncated-polynomial evaluation certifies existence of a capped monomial.
The proof uses only 7 successful ordered edge types. See CATLIN_ONE_HIGH_RIGIDITY.md."""
from check_catlin import *
from concurrent.futures import ProcessPoolExecutor
def cases():
    seen=set();pairs=[]
    for x,y in itertools.permutations(range(1,15),2):
        if not joined(x,y): continue
        bx,by=x//3,y//3
        key=min((bx,by),((-bx)%5,(-by)%5))
        if key in seen: continue
        seen.add(key);pairs.append((x,y))
    return pairs
def check_pair(pair):
    x,y=pair
    rest=[v for v in V if v not in (0,x)]
    edges=[e for e in EDGES if 0 not in e and x not in e]
    cap={v:6-int(joined(v,0))-int(joined(v,x) and v!=y) for v in rest}
    return (x//3,y//3,*(capped_value(rest,edges,cap,s,p) for s,p in enumerate(PRIMES)))
def check_spare(y):
    rest=[v for v in V if v!=0]
    edges=[e for e in EDGES if 0 not in e]
    cap={v:6-int(joined(v,0) and v!=y) for v in rest}
    return (y,*(capped_value(rest,edges,cap,s,p) for s,p in enumerate(PRIMES)))
if __name__=='__main__':
    with ProcessPoolExecutor(max_workers=8) as e:
        for r in e.map(check_spare,(1,3)):
            print('spare',r);assert all(r[1:])
        for r in e.map(check_pair,cases()):
            print('pair',r)
            if r[:2]!=(2,1):assert all(r[2:])
