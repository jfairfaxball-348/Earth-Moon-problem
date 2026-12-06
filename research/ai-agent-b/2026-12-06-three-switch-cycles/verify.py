"""Recheck literal negative geometry and the entire addition-triple prefilter."""
import functools
import itertools as it
import json
from collections import Counter
from pathlib import Path

d = json.loads(Path(__file__).with_name('root00.json').read_text())
V = set(range(21))
E = {tuple(e) for e in d['E']}
assert len(E) == 99 and all(0 <= u < v < 21 for u,v in E)
x,y = d['x'],d['y']
S0 = {x,y,21}
X = set(d['side']) - S0
Y = V - X - S0
assert min(len(X),len(Y))>3
def cross(e):
    u,v=e
    return (u in X and v in Y) or (u in Y and v in X)
assert not any(map(cross,E))
spokes={(u,21) for u in V}

@functools.lru_cache(None)
def lookup(k):
    B={e:1<<i for i,e in enumerate(it.combinations(range(k),2))}
    C=set()
    for j in range(3,k+1):
        for W in it.combinations(range(k),j):
            for p in it.permutations(W[1:]):
                if p[0]>p[-1]:continue
                R=(W[0],)+p
                C.add(sum(B[tuple(sorted(e))] for e in zip(R,R[1:]+R[:1])))
    b=bytearray(1<<len(B))
    for u,v in it.combinations(sorted(C),2):
        if not u&v:b[u|v]=1
    for i in range(len(B)):
        bit=1<<i
        for j in range(len(b)):
            if j&bit and b[j^bit]:b[j]=1
    return b

def passes(S,H):
    k=len(S)
    if k<=4:return False
    m=sum(1<<i for i,e in enumerate(it.combinations(sorted(S),2)) if e in H)
    return bool(lookup(k)[m])

for r in d['cases']:
    A={tuple(e) for e in r['add']}
    R={tuple(e) for e in r['delete']}
    W=set(r['cut'])
    assert len(A)==len(R)==3 and R<=E and not A&E
    H=(E-R)|A|spokes
    assert W <= V|{21} and 3<=len(W)<=6
    live=(V|{21})-W
    seen={min(live)}
    while True:
        new=seen|{v for u,v in H if u in seen and v in live}|{u for u,v in H if v in seen and u in live}
        if new==seen:break
        seen=new
    assert seen != live
    assert not passes(W,H)
print('checked',len(d['cases']),'labelled literal separator obstructions')

C=Counter()
U=sorted(set(it.combinations(range(21),2))-E)
for A in it.combinations(U,3):
    K=[e for e in A if cross(e)]
    if len(K)<2:
        C['cut'+str(3+len(K))]+=1
        continue
    H=E|spokes|set(A)
    for mask in range(1<<len(K)):
        S=S0|{e[1-(mask>>i&1)] for i,e in enumerate(K)}
        if not passes(S,H):
            C['cut'+str(len(S))]+=1
            break
    else:
        thin=False
        for u,v in A:
            if not any(tuple(sorted((u,w))) in H and tuple(sorted((v,w))) in H for w in V-{u,v}):
                thin=True
                break
        if thin:
            C['new_edge_thin']+=1
        else:
            C['retained']+=1
assert dict(C)==dict(cut3=1330,cut4=33381,cut5=89475,cut6=17583,new_edge_thin=36352,retained=43694),C
assert sum(C.values())==221815
print('exhaustive addition-triple prefilter:',dict(C))
