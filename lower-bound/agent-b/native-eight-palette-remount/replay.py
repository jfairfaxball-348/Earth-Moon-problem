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

def projected(H):
    V=range(25);U=(1<<25)-1
    T=[code(q)for q in I.combinations(V,3)if not E(q)&H]
    Q=[code(q)for q in I.combinations(V,4)if not E(q)&H]
    assert Q and all(a&b for a,b in I.combinations(Q,2))
    assert all(E(q)&H for q in I.combinations(V,5))
    A=[[]for u in V]
    for t in T:
        for u in bits(t):A[u].append(t)
    @lru_cache(None)
    def pack(M):
        if not M:return True
        S=min(([t for t in A[u]if t&M==t]for u in bits(M)),key=len)
        return any(pack(M^t)for t in S)
    P={q for q in Q if pack(U^q)}
    return P|{t for q in P for t in T if not t&q and pack(U^(q|t))},P

D=json.loads(Path(__file__).with_name('graphs.json').read_text())
F=draw(D['donor'])
proper(D['donor']['word9'],F,9,25)
assert all(E(q)&F for q in I.combinations(range(25),4))
for d in D['controls']:
    U=draw(d);r=d['reader'];assert d['n']==26 and r==25
    H=F-set(map(tuple,d['deleted']))
    S=set(d['support'])
    assert U==H|{(u,r)for u in S}
    A,Q=projected(H)
    assert A=={code(q)for q in d['projected_classes']}
    assert Q=={code(q)for q in d['old_quartets']}
    assert A and all(code(S)&q for q in A)
    proper(d['word9'],U,9,26)
    print(f"26/{len(U)} native, exact nine; {len(S)} reader spokes hit all {len(A)} old eight-colour classes")
g=D['fork'];opened=set(map(tuple,g['opened']));H=F-opened
_,Q=projected(H)
assert Q=={code(q)for q in g['quartets']}
assert all(0 in set(bits(q)) and sum(i in set(bits(q))for _,i in opened)==1 for q in Q)
seen=set()
for w in g['example_words8']:
    proper(w,H,8,25)
    seen.add(tuple((i,j)for i,j in sorted(opened)if w[i]==w[j]))
assert seen=={(z,)for z in opened}
print('25/121 native: exactly one of the two opened contacts is monochromatic in every eight-colouring, and both modes occur.')
