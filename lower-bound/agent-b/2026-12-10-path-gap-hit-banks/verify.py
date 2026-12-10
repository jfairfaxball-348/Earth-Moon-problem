"""Check actual path-rim frames and conditional K8 palette-repetition banks."""
from itertools import combinations,product,permutations
from pathlib import Path
import json
from rotation import rotation
def e(a,b):return tuple(sorted((a,b)))
def K(V):return set(combinations(sorted(V),2))
def draw(n,L,R):
    L=[set(map(tuple,q))for q in L]
    assert len(L)==2 and not L[0]&L[1]
    for p,r in zip(L,R,strict=True):
        assert len(r)==n and all(0<=a<b<n for a,b in p);rotation(r,p)
    return L
def dis(n,E,S,a,b):
    W={u:set()for u in range(n)if u not in S}
    for u,v in E:
        if u in W and v in W:W[u].add(v);W[v].add(u)
    visited={a};todo=[a]
    for v in todo:
        for u in sorted(W[v]-visited):
            visited.add(u);todo.append(u)
    return b not in visited
def colour(E,n,base):
    # The small assemblies' private vertices all form one literal clique.
    V=range(10,n);A={u:{base[v]for v in range(10)if e(u,v)in E}for u in V}
    avail=list(range(9))
    for w in permutations(avail,len(V)):
        if all(w[u-10]not in A[u]for u in V):
            p=list(base)+list(w);assert all(p[u]!=p[v]for u,v in E)
            return p
F=K(range(6))|{(u,v)for u,v in product(range(6),range(6,10))}|{(6,7),(7,8),(8,9)}
G={(6,8),(6,9),(7,9)};reference=4
D=json.loads(Path(__file__).with_name('certificate.json').read_text())
names=('0101','0102','0120','0121')
for z in D['frames']:
    L=draw(z['n'],z['p'],z['rot']);assert L[0]|L[1]==F and z['n']==10
    assert set(z['slots'])=={f'{a},{b}'for a,b in G} and all(z['slots'].values())
    for k,Q in z['slots'].items():
        a,b=map(int,k.split(','))
        for h,S in Q:
            assert len(S)==2 and reference not in S and set(S)<=set(range(6))
            assert dis(10,L[h],S,a,b)
print('five native frames with a real two-site cut for each selected gap')
for d in D['banks']:
    n=d['n'];L=draw(n,d['pages'],d['rot']);E=L[0]|L[1];V=set(range(10,n));p=d['banks']
    assert len(p)==1 and d['reference']==reference
    _,S,a,b,W=p[0]
    assert e(a,b)in G and set(W)==V and set(S)<=set(range(6)) and reference not in S
    assert len(S)+len(W)==8
    Y=F|K(V|set(S))
    for u in W:
        T={e(u,k)for k in (a,b)}&E;assert len(T)==1
        Y|=T
    assert Y==E
    modes=[]
    for name in names:
        w=colour(E,n,list(range(6))+[6+int(c)for c in name])
        if w:
            modes.append(name)
            if w[a]==w[b]:assert any(w[u]==w[reference]for u in W)
    assert modes==list(names)
    print(n,len(E),f'conditional old hue 4 hit if {a}={b}',modes,list(map(len,L)))
