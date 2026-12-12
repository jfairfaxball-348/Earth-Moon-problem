#!/usr/bin/env python3
import json
from itertools import combinations
from pathlib import Path
from rotation_replay import edge, verify_pages

def E(d):
    ret={edge(*q) for q in d['edges']}
    assert len(ret)==len(d['edges'])
    return ret

def clique(S):
    return {edge(a,b) for a,b in combinations(S,2)}

def planar_word(d):
    Q=verify_pages(d)
    A=E(d)
    assert Q[0]|Q[1]==A
    w=d['word9']
    assert set(w)==set(range(9)) and len(w)==d['n'] and all(w[a]!=w[b] for a,b in A)
    return Q,A

def source(d):
    Q,A=planar_word(d)
    n=d['n']
    H=clique(range(2,9))
    for i,(x,y,z,s) in enumerate(d['splices']):
        assert x<z and y<z and z==9+6*i
        fresh=list(range(z,z+6))
        H.remove(edge(x,y))
        if s:
            assert 1<=s<=5
            H|=clique(fresh)|{edge(x,v) for v in fresh[:s]}|{edge(y,v) for v in fresh[s:]}
        else:
            H|=clique([x,*fresh])-{edge(x,z)}
            H.add(edge(y,z))
    assert A==H|{(0,1)}|{(u,v) for u in (0,1) for v in range(2,n)}
    missing=next(P for P in Q if (0,1) not in P)
    verify_pages(dict(n=n,pages=[sorted(missing|{(0,1)}),[]],
                      rot=[d['augmented_missing_anchor_rotation'],[[] for _ in range(n)]]))
    return A

d=json.loads(Path(__file__).with_name('graphs.json').read_text())
D={g['n']:source(g) for g in d['donors']}
for a in d['arms']:
    P,F=planar_word(a)
    H={(0,1)}
    U={0,1}
    for order,I in zip(a['source_orders'],a['groups'],strict=True):
        assert len(I)==order-2 and not U&set(I)
        U|=set(I)
        M=[0,1,*I]
        H|={edge(M[x],M[y]) for x,y in D[order]}
    assert U==set(range(a['n'])) and F==H
    print(f'{a["n"]}/{len(F)} actual shared-anchor assembly; edges {tuple(map(len,P))}')

a=d['arms'][-1]
assert a['n']==53 and a['source_orders']==[15,21,21]
previous=E(a)
for b,counts in zip((d['first'],d['second']),([2,5,0],[1,2,4]),strict=True):
    P,F=planar_word(b)
    v=b['n']-1
    X=set(b['reader_contacts'])
    assert {0,1}<=X and max(X)<53 and len(X)==9
    assert F==previous|{(u,v) for u in X}
    assert [len(set(g)&X) for g in a['groups']]==counts
    f=tuple(b['held'])
    w=b['word9_blank']
    assert len(w)==b['n'] and set(w)==set(range(9))
    assert f in F-previous and w[f[0]]==w[f[1]]
    assert all(w[u]!=w[v] for u,v in F-{f})
    assert {w[u]for u in X}==set(range(9))
    previous=F
    print(f'{b["n"]}/{len(F)} actual cross-arm held spoke, distributed contacts {counts}, still nine')

c=d['comparison']
P,F=planar_word(c)
assert c['n']==57 and c['old']==55 and len(F)==301
assert tuple(map(len,P))==(150,151) and c['arm_pair']==[1,2]
S,T=map(set,c['body_supports'])
assert (len(S),len(T))==(6,6) and S<=set(a['groups'][1]) and T<=set(a['groups'][2])
N=S|{0,1}
M=T|{0,1}
f=(55,56)
assert c['held']==list(f)
assert F==previous|{(u,55)for u in N}|{(u,56)for u in M}|{f}
w=c['word9_blank']
assert len(w)==57 and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in F-{f})
assert w[55]==w[56] and w[55] not in (w[0],w[1])
assert len({w[u]for u in N})==len({w[u]for u in M})==8
print('57/301: 150+151 spherical, real cross-arm spare comparison on the whole prior board')

c=d['triangle_source']
P,F=planar_word(c)
assert c['n']==57 and len(F)==301 and P[0]|P[1]==F
assert c['arm_pair']==[1,2] and c['held']==[55,56]
A,B=map(set,c['body_supports'])
assert len(A)==len(B)==6 and A<=set(a['groups'][1]) and B<=set(a['groups'][2])
assert F==previous|{(u,55)for u in A|{0,1}}|{(u,56)for u in B|{0,1}}|{(55,56)}
t=d['triangle']
P,F1=planar_word(t)
U=set(t['spare_support'])|{0,1}
assert len(U)==7 and max(U)<53
assert t['triangle']==[55,56,57] and t['held']==[56,57]
assert t['n']==58 and len(F1)==310 and tuple(map(len,P))==(157,153)
assert F1==F|{(u,57)for u in U|{55,56}}
w=t['word9_blank']
assert len(w)==58 and set(w)==set(range(9))
assert all(w[u]!=w[v]for u,v in F1-{(56,57)})
assert w[57]==w[56] and w[55]!=w[56]
assert {w[u]for u in U}==set(range(9))-{w[55],w[56]}
print('58/310: 157+153 spherical; comparison triangle covers both actual available hues')

g=d['diamond']
P,F2=planar_word(g)
X=set(g['old_neighbours'])
assert g['n']==59 and len(F2)==319 and tuple(map(len,P))==(162,157)
assert F2==F1|{(u,58)for u in X} and len(X)==9
assert X&{55,56,57}=={55,57} and g['old_triangle_touch']==[55,57]
assert g['held']==[57,58]
w=g['word9_blank']
assert len(w)==59 and set(w)==set(range(9))
assert all(w[u]!=w[v]for u,v in F2-{(57,58)})
assert w[57]==w[58] and {w[u]for u in X}==set(range(9))
print('59/319: 162+157 spherical; two actual comparison triangles share an edge, still nine')
