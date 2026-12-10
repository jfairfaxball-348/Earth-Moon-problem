"""Check native split-rank-seven squares. Python standard library only."""
from itertools import combinations,product
from pathlib import Path
import json

def e(u,v):
    return tuple(sorted((u,v)))

def plane(n,page,rotation):
    assert len(rotation)==n
    assert all(len(x)==len(set(x))for x in rotation)
    darts={(v,u)for v,ns in enumerate(rotation)for u in ns}
    assert len(darts)==2*len(page) and darts=={d for u,v in page for d in ((u,v),(v,u))}
    todo=set(range(n))
    while todo:
        seed=min(todo);W={seed};stack=[seed]
        while stack:
            for v in rotation[stack.pop()]:
                if v not in W:W.add(v);stack.append(v)
        todo-=W
        if len(W)==1:continue
        L={(u,v)for u,v in darts if u in W}
        m=len(L)//2;f=0
        while L:
            start=min(L);u,v=start
            while True:
                L.remove((u,v));q=rotation[v]
                u,v=v,q[(q.index(u)-1)%len(q)]
                if (u,v)==start:break
            f+=1
        assert len(W)-m+f==2

def clique_pentagon(J,E,rank):
    assert len(J)==rank+5
    Q={u for u in J if all(e(u,v)in E for v in J-{u})}
    assert len(Q)==rank
    C=J-Q;N={u:{v for v in C-{u}if e(u,v)in E}for u in C}
    assert all(len(S)==2 for S in N.values())
    # A simple 2-regular graph on five vertices must be the 5-cycle.
    return rank+3

def check(D,mount):
    n=D['n'];P=[set(map(tuple,p))for p in D['pages']];R=set(range(4))
    assert all(len(p)==len(q)for p,q in zip(P,D['pages']))
    assert not P[0]&P[1]
    E=set.union(*P)
    assert all(0<=u<v<n for u,v in E)
    for p,Z in zip(P,D['rot']):plane(n,p,Z)
    assert E&set(combinations(range(4),2))=={(0,1),(1,2),(2,3),(0,3)}
    J=set(range(14 if mount else 4,n))
    A=set(D['roles']);assert A<=J
    assert clique_pentagon(J,E,4)==7
    assert {f for f in E if len(set(f)&J)==1}=={e(u,a)for u,a in product(J,[1,3])}|{e(u,0 if u in A else 2)for u in J}
    # 1 != 3 and 0 == 2 excludes three distinct colours at every J vertex.
    # J then needs seven of the six remaining colours, so (True,False) is impossible.
    if mount:
        assert n==23 and len(E)==122 and sorted(map(len,P))==[60,62]
        U=set(range(4,14));assert clique_pentagon(U,E,5)==8
        assert all(e(2,u)in E and sum(e(x,u)in E for x in (1,3))==1 for u in U)
        assert all(e(0,u)not in E for u in U)
        # U requires eight distinct colours and every vertex avoids colour(2).
        # If 1=3 it avoids a second distinct colour, contradicting 9.
        # Consequently both opposite pairs differ; proper 9 supplied below.
        expected={'(False, False)'}
    else:
        assert n==13 and len(E)==62
        expected={'(False, False)','(False, True)','(True, True)'}
    assert set(D['modes'])=={'(False, False)','(False, True)','(True, False)','(True, True)'}
    assert {k for k,v in D['modes'].items()if v is not None}==expected
    for k,v in D['modes'].items():
        if v is None:continue
        assert len(v)==n and set(v)<=set(range(9))
        assert all(v[a]!=v[b]for a,b in E)
        assert k==str((v[0]==v[2],v[1]==v[3]))

if __name__=='__main__':
    D=json.loads((Path(__file__).parent/'certificate.json').read_text())
    assert len(D['caps'])==7 and len(D['mounts'])==2
    for d in D['caps']:check(d,False)
    for d in D['mounts']:check(d,True)
    print('Seven native 13/62 implication receivers and two exact-nine 23/122 rainbow squares verified.')
