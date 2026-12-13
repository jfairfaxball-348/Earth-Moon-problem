"""Verify native eight-palette readers and exact opened-star XOR without SAT."""
from pathlib import Path
import itertools as I,json
from functools import lru_cache

def edge(u,v):
    return min(u,v),max(u,v)
def E(S):
    return set(I.combinations(sorted(S),2))
def bits(M):
    while M:
        a=M&-M;M^=a;yield a.bit_length()-1
def code(S):
    return sum(1<<u for u in S)

def proper(w,F,k,n):
    assert len(w)==n and set(w)==set(range(k)) and all(w[u]!=w[v]for u,v in F)

def draw(d):
    n=d['n']
    S=set(map(tuple,d['edges']))
    P=[set(map(tuple,q))for q in d['pages']]
    assert len(P)==len(d['rot'])==2 and not P[0]&P[1] and S==P[0]|P[1]
    assert all(0<=u<v<n for u,v in S)
    for G,R in zip(P,d['rot']):
        if isinstance(R,dict): R=[R[str(u)]for u in range(n)]
        assert len(R)==n and all(len(set(L))==len(L)for L in R)
        assert {(u,v)for u,L in enumerate(R)for v in L}=={z for a,b in G for z in ((a,b),(b,a))}
        T=set(range(n))
        while T:
            x=min(T);T.remove(x);Q=[x]
            for u in Q:
                for v in R[u]:
                    if v in T:T.remove(v);Q.append(v)
            if len(Q)==1:continue
            D={(u,v)for u in Q for v in R[u]};m=len(D)//2;f=0
            while D:
                x=y=min(D);f+=1
                while y in D:
                    D.remove(y);u,v=y;L=R[v];y=(v,L[(L.index(u)-1)%len(L)])
                assert x==y
            assert len(Q)-m+f==2
    return S

D=json.loads(Path(__file__).with_name('graphs.json').read_text())
F=draw(D['donor']);V=range(25);U=(1<<25)-1
assert all(E(s)&F for s in I.combinations(V,4))
proper(D['donor']['word9'],F,9,25)
for d in D['charts']:
    root=d['root'];del0=set(map(tuple,d['deleted']));H=F-del0;spokes={next(v for v in e if v!=root)for e in del0}
    assert all(root in e for e in del0) and del0<=F
    S=set(d['support']);A=draw(d);assert A==H|{(u,25)for u in S}
    T=[code(s)for s in I.combinations(V,3)if not E(s)&H]
    rows=[[]for a in V]
    for t in T:
        for a in bits(t):rows[a].append(t)
    @lru_cache(None)
    def pack(M):
        if not M:return True
        L=min(([s for s in rows[a]if M&s==s]for a in bits(M)),key=len)
        return any(pack(M^s)for s in L)
    modes={u:set()for u in spokes}
    for t in I.combinations([v for v in V if v!=root],3):
        p=tuple(sorted((*t,root)));Q=code(p)
        if E(p)&H or not pack(U^Q):continue
        use=set(t)&spokes;assert len(use)==1
        C=modes[next(iter(use))];C.add(Q)
        C.update(z for z in T if not Q&z and pack(U^(Q|z)))
    assert all(modes.values())
    support=code(S)
    forbid={u for u,C in modes.items()if all(support&z for z in C)}
    assert forbid==set(d['forbidden_modes'])
    assert set(d['possible_modes'])==spokes-forbid
    assert d['k']==(9 if forbid==spokes else 8)
    proper(d['word'],A,d['k'],26)
    print(f"26/{len(A)} native; exact {d['k']} colours, {len(forbid)}/{len(spokes)} excluded old eight modes.")
