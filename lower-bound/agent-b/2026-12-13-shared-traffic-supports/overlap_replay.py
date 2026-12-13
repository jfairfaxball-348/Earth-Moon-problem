"""Exact portable ordinary-nine chart replay with two physical shared labels."""
from itertools import combinations,product
from pathlib import Path
import base64,gzip,json,sys
from replay_four_ref_lib import geometry,proper,P,e,slot_owner
def allwords(d,important):
    F=geometry(d);H=d['hubs'];R=d['rim'];C=d['refs'];g=tuple(d['hold']);V=set(H+R);G=F-{g}
    F0={e(u,v)for u,v in combinations(H,2)}|{e(u,v)for u,v in product(H,R)}
    rim={g for g in F if set(g)<=set(R)}
    assert len(rim)==5 and all(sum(v in t for t in rim)==2 for v in R)
    assert {g for g in F if set(g)<=V}==F0|rim and g in F
    out={}
    for w in product(range(6,9),repeat=5):
        if tuple(dict.fromkeys(w))!=(6,7,8):continue
        Y=dict(zip(R,w))|dict(zip(H,range(6)))
        if any(Y[u]==Y[v]for u,v in rim):continue
        L=[set(range(9))-{Y[v]for v in V if e(u,v)in G}for u in C]
        for Z in product(*[sorted(S)for S in L]):
            A=Y|dict(zip(C,Z));q=[A[i]for i in range(d['n'])]
            if any(q[u]==q[v]for u,v in G):continue
            proper(q,d['n'],G)
            code=''.join(str(int(q[u]>=6))for u in C)
            # Only equality among named interface colours matters for mixing,
            # so normalize those hues independently for efficient projection.
            t=tuple(q[i]for i in important);D={h:i for i,h in enumerate(dict.fromkeys(t))}
            out.setdefault((code,tuple(D[h]for h in t)),q)
    return out
def verify(d):
    F=geometry(d);proper(d['word9'],d['n'],F)
    parent=d.get('parent',d)
    A,B=parent['A'],parent['B'];a,g=slot_owner(A);b,h=slot_owner(B)
    if a!=b:h=h[::-1]
    J=parent['mapping']
    if parent is not d:
        f=d['fold_map']
        assert all(f[u]==u for u in range(A['n']))
        J=[f[u]for u in J]
    C=set(range(A['n']))&set(J)
    assert len(C)in (2,3) and len(J)==len(set(J))==B['n']
    X=set(A['hold']);Y={J[v]for v in B['hold']};S=X&Y
    assert len(S)==1 and S<=C
    u=next(iter(X-S));v=next(iter(Y-S));assert u!=v
    br=e(u,v);assert br==tuple(d['held']) and parent['page']==a
    Q=[P0|{e(J[x],J[y])for x,y in P1}for P0,P1 in zip(g,h)]
    Q[a].add(br)
    assert F==set.union(*Q)
    for p,q in zip(P(d),Q):assert p<=q
    C=tuple(sorted(C));I=tuple(J.index(i)for i in C)
    W=allwords(A,C+(u,));Z=allwords(B,I+(J.index(v),))
    got={};types={};lost=set()
    m=0
    for (s,x),p in W.items():
        for (t,y),q in Z.items():
            if x[:-1]!=y[:-1]:continue
            # Build a concrete colour permutation on all named hues.
            k={q[i]:p[j]for i,j in zip(I,C)};assert len(set(k.values()))==len(k)
            w=q[J.index(v)]
            if w in k and k[w]==p[u]:continue
            if w not in k:k[w]=next(z for z in range(9)if z not in set(k.values())|{p[u]})
            k.update(zip(sorted(set(range(9))-k.keys()),sorted(set(range(9))-set(k.values()))))
            q0=dict(enumerate(p))
            assert all(q0[j]==k[q[i]]for i,j in zip(I,C))
            q0.update({t:k[q[i]]for i,t in enumerate(J)})
            w0=[q0[i]for i in range(d['n'])];proper(w0,d['n'],F)
            g0=s+t;got.setdefault(g0,w0);types.setdefault((g0,int(x[0]==x[1])),w0)
    assert got
    if 'profiles'in d:assert sorted(got)==d['profiles']
    print('True shared-pair router',d['n'],len(F),list(map(len,P(d))),parent['second_hub'],'profiles',len(got),'shared-hue refinements',len(types), 'pre-reserve equal faces',d.get('held'))
    return sorted(got)
if __name__=='__main__':
    P0=Path(__file__).with_name('cert.b64')
    D=json.loads(gzip.decompress(base64.b64decode(P0.read_bytes())))
    for d in D['overlap']:
        s=verify(d)
        assert len(s)==d['expected_profiles']
