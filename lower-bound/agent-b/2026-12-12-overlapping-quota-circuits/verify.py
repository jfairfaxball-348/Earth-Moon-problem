#!/usr/bin/env python3
import base64,json,zlib
from itertools import combinations,product
from pathlib import Path
from collections import Counter
from rotation_replay import edge,verify_pages

def complete(nodes):
    return {edge(a,b)for a,b in combinations(nodes,2)}

def tile(groups):
    return complete(range(11))-{edge(root,tail)for root,*tails in groups for tail in tails}

def es(d):
    s={edge(*x)for x in d['edges']}
    assert len(s)==len(d['edges'])
    return s

def checkword(d,A,k):
    w=d['word10']if k==10 else d['word9']
    assert len(w)==d['n'] and set(w)==set(range(k)) and all(w[u]!=w[v]for u,v in A)

GG=((0,1,5),(2,1,3),(4,3,5))
TT=((0,3,4),(1,3,5),(2,3,6))
raw=json.loads(Path(__file__).with_name('graphs.json').read_text())
data=json.loads(zlib.decompress(base64.b64decode(raw['zlib_base64'])))
for name,groups in [('crown',GG),('common',TT)]:
    d=data[name]
    S=verify_pages(d)
    A=es(d)
    assert S[0]|S[1]==A==tile(groups) and len(A)==49
    checkword(d,A,8)
    print(name,'native 11/49',tuple(map(len,S)))

def atlas(d,groups,mode):
    M=[dict(q)for q in d['tile_maps']]
    t=len(M);seen=Counter();roots={x for x,*_ in groups}
    for q in M:
        assert set(q)==set(range(11))and len(set(q.values()))==11
        seen.update(q.values())
    assert set(seen)==set(range(d['n']))
    A=set()
    for q in M:A|={edge(q[x],q[y])for x,y in tile(groups)}
    private=set();owned=set();S=[]
    for line in d['seams']:
        a,b,i,j=line[:4]
        assert a!=b and (a,i) not in owned and (b,j) not in owned
        owned|={(a,i),(b,j)};S.append((a,b))
        ra,*X=groups[i];rb,*Y=groups[j]
        assert M[a][ra]==M[b][rb] and seen[M[a][ra]]==2
        if mode=='quotient':
            x,y=X[1],Y[1]
            assert M[a][3]==M[b][3]==d['global_tail']
            expect={edge(M[a][x],M[b][y])}
            reported={edge(*line[4])}
        else:
            relaxed=line[4] if mode=='prism'else True
            drop=(1,1)if mode=='prism'else (3,3)
            expect={edge(M[a][x],M[b][y])for x,y in product(X,Y)if not relaxed or (x,y)!=drop}
            reported={edge(*f)for f in line[-1]}
        assert expect==reported and not A&reported
        A|=reported
    assert len(owned)==3*t and len(set(map(frozenset,S)))==3*t//2
    for q in M:
        for x,v in q.items():
            if x not in roots:
                if mode=='quotient' and x==3:assert seen[v]==t
                else:assert seen[v]==1
    assert A==es(d)
    checkword(d,A,10)
    assert all(sum(v in f for f in A)>=9 for v in range(d['n']))
    return A,M,S
p=data['prism'];A,M,S=atlas(p,GG,'prism')
k=p['ring_size'];assert k%2 and len(M)==2*k
assert len(A)==108*k and p['n']==19*k
R={(min(a,b),max(a,b))for a,b,i,j,q,f in p['seams']if q}
assert R=={edge(h*k+i,h*k+(i+1)%k)for h in (0,1)for i in range(k)}
assert all({i,j}=={0,1}if q else i==j==2 for a,b,i,j,q,F in p['seams'])
print(f'{p["n"]}/{len(A)} exact ten by two odd-cycle matching bounds, geometry not certified')
for mode in ('tutte','excluded_quotient'):
    d=data[mode]
    A,M,S=atlas(d,TT,'quotient'if mode=='excluded_quotient'else mode)
    L=[set(s)for s in d['lobes']]
    assert set().union(*L)==set(range(1,16)) and [len(l)for l in L]==[5,5,5]
    for l in L:
        cross=[(a,b)for a,b in S if (a in l)!=(b in l)]
        assert len(cross)==1 and 0 in cross[0]
    assert (d['n'],len(A))==((137,808)if mode=='excluded_quotient'else(152,856))
    print(f'{d["n"]}/{len(A)} exact ten by the three-lobe matching obstruction; '+('global quotient excluded geometrically'if mode=='excluded_quotient'else'private-return geometry excluded (verification below)'))

for groups in (GG,TT):
    V=set(range(11));B=tile(groups)
    for k in (3,4,5):
        for X0 in combinations(sorted(V),k):
            X=set(X0);Y=V-X
            assert any(all(edge(u,v)in B for u in U for v in W)
                       for U in combinations(sorted(X),3) for W in combinations(sorted(Y),3))
print('957 literal cross-cut K3,3 checks per tile; the labelled separated-tail 152/856 also has the private-return obstruction')
