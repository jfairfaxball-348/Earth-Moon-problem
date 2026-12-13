"""Independent exact palette projection with literal spherical rotations."""
from collections import Counter
from itertools import combinations,product
from pathlib import Path
import base64,json,zlib
from rotation_replay import edge,verify_pages
data=json.loads(Path(__file__).with_name('certificates.json').read_text())
D=json.loads(zlib.decompress(base64.b64decode(data['packed'])))
def E(rows):return {edge(*f)for f in rows}
def K(V):return {edge(*f)for f in combinations(sorted(V),2)}
def canon(w):
    C={};return tuple(C.setdefault(v,len(C))for v in w)
def ps(k):
    if k==0:return [()]
    return [r+(c,)for r in ps(k-1)for c in range(max(r,default=-1)+2)]
def word(w,A,n):
    assert len(w)==n and set(w)==set(range(9))
    assert all(w[u]!=w[v]for u,v in A)

fives=range(5);rim=range(5,10);reserve=10
cycle={(5,6),(6,7),(7,8),(8,9),(5,9)}
scope=K(fives)|{edge(u,v)for u in fives for v in rim}|cycle|{(u,10)for u in range(10)}
cl=K((10,11,12)); V=set(range(13))
tile_sets=[];constraints=[];base=set()
for s in D['panels']:
    d=s['tile'];M=dict(s['map']);H=E(d['edges'])
    assert H==set.union(*verify_pages(d)) and scope|cl<=H
    assert H&K(range(11))==scope
    assert set(M)==V and len(set(M.values()))==13 and M[10]==6
    boundary=tuple(i for i in range(6)if i in M.values())
    inv={v:u for u,v in M.items()};table=set()
    for C in product(range(3),repeat=5):
        if C!=canon(C) or any(C[i]==C[(i+1)%5]for i in range(5)):continue
        assert len(set(C))==3
        A=list(range(5))+[5+c for c in C]+[8]
        F=[set(range(8))-{A[v]for v in range(10)if edge(j,v)in H}for j in (11,12)]
        for a,b in product(*F):
            if a==b:continue
            w=A+[a,b];word(w,H,13)
            table.add(canon(w[inv[u]]for u in boundary))
    constraints.append((boundary,table))
    tile_sets.append(set(M.values()))
    base|={edge(M[u],M[v])for u,v in H}
C=Counter(v for X in tile_sets for v in X)
assert {u for u,v in C.items()if v>1}==set(range(7))
R={p for p in ps(6)if all(canon(p[i]for i in b)in T for b,T in constraints)}
A=D['base']
assert base==set.union(*verify_pages(A)) and len(base)==163
assert R=={tuple(p)for p in D['base_modes']}
R={p for p in R if p[1]!=p[4]}
assert (1,4) not in base
assert R=={(0,1,1,2,2,3),(0,1,1,2,3,4),(0,1,2,3,3,4),(0,1,2,3,4,5)}
for row in D['after']:
    X=set.union(*verify_pages(row))
    assert base|{(1,4)}<=X==E(row['edges'])
    V=set()
    for m,w in row['mode_words']:
        word(w,X,31);assert tuple(m)==canon(w[:6]);V.add(tuple(m))
    assert V==R
    print(row['n'],len(X),'native exact nine, exactly four six-label modes checked')
