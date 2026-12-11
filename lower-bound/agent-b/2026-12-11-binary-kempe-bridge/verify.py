"""Verify a physical Kempe bridge with the chosen equal-end nine-colouring."""
import itertools as it
import json
from pathlib import Path
from rotation_replay import edge, verify_pages

def proper(n,E,w):
    assert len(w)==n and all(type(c) is int and 0<=c<9 for c in w)
    assert all(w[u]!=w[v] for u,v in E)

def audit(d):
    E=verify_pages(d);n=d['n'];x,y=r=tuple(d['reserve']);F=d['frame']
    assert r in E and F==list(range(31,39)) and set(it.combinations(F,2))<=E
    w=d['rank9_before'];proper(n,E-{r},w);assert w[x]==w[y]
    D=d['named_hue_modes'];assert sorted(map(int,D))==list(range(9))
    S=set()
    for k,z in D.items():
        h=int(k)
        if z is False:
            assert h<8 and edge(x,F[h]) in E
        else:
            proper(n,E,z)
            assert [z[v]for v in F]==list(range(8)) and z[x]==h
            S.add(h)
    return E,S

def connected(n,E,w,x,y,colour):
    L=[[]for _ in range(n)]
    for a,b in E:
        if w[a] in (w[x],colour) and w[b] in (w[x],colour):
            L[a].append(b);L[b].append(a)
    seen={x};stack=[x]
    for a in stack:
        for b in L[a]:
            if b not in seen:
                seen.add(b);stack.append(b)
    return y in seen

def main():
    D=json.loads(Path(__file__).with_name('certificate.json').read_text())
    A={k:audit(d) for k,d in D.items()}
    d=D['locked'];p=D['binary5'];r=(30,31);E,Q=A['binary5'][0],A['locked'][0]
    w=d['rank9_before']
    assert p['rank9_before']==w and d['n']==p['n']==48 and len(E)==232 and len(Q)==234
    assert Q==E|{(4,30),(4,31)} and w[4] not in {w[v]for v in d['frame']}
    assert A['binary5'][1]==A['locked'][1]=={5,8}
    for c in range(9):
        if c==w[30]:
            continue
        assert connected(48,E-{r},w,*r,c)==(c!=w[4])
        assert connected(48,Q-{r},w,*r,c)
    print('48/234: both planar layers checked; two new edges close all one-swap escapes of the saved equal word.')
    assert A['three'][1]=={3,6,8} and A['binary3'][1]=={3,8}
    assert A['binary3'][0]==(A['three'][0]-{(30,40)})|{(30,37)}
    assert len(A['binary3'][0])==232
    print('48/232: independent edge exchange leaves named hue 3 or the spare.')

if __name__=='__main__':
    main()
