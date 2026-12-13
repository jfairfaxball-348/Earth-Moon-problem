"""Replay the shared actual body and the 30-site colour-only composition."""
import json,itertools as it
from pathlib import Path
from rotation_replay import verify_pages
D=json.loads(Path(__file__).with_name('graphs.json').read_text())
def e(u,v):return min(u,v),max(u,v)
def K(A):return set(it.combinations(sorted(A),2))
def fan(d):
    n=d['n'];P=verify_pages(d);E=P[0]|P[1]
    r,z,u=d['reader'],d['cap'],d['hub'];B=set(d['body']);H=set(d['holes']);V=set(d['ports'])
    assert len(B)==9 and len(H)==2 and H<=B and len(V)==n-12
    assert set(range(n))==B|{r,z,u}|V
    K0={a for a in B if all(e(a,b)in E for b in B-{a})};C=B-K0
    assert len(K0)==4 and len(C)==5 and all(sum(v in p for p in E&K(C))==2 for v in C)
    assert all(e(a,b)in E for a in (r,z)for b in B|{u})and e(r,z)in E
    assert {b for b in B if e(u,b) not in E}==H and next(iter(K(H)))in E
    for w in V:
        assert {b for b in range(n)if b!=w and e(w,b)in E}=={r}|H
    word=d['word9'];assert len(word)==n and len(set(word))==9 and all(word[a]!=word[b]for a,b in E)
    assert (len(B),len(E))==(9,59+3*len(V))
    return P
base=None
for d in D['charts']:
    Q=fan(d);n=d['n'];v=d['duplicated_port']
    if base is None:
        base=Q
        N=[{b if a==v else a for a,b in P if v in (a,b)}for P in Q]
        assert sorted(map(len,N))==[1,2]
    else:
        assert Q==[p|{(a,w)for a in N[i]for w in range(14,n)}for i,p in enumerate(base)]
    print(f'Actual {n}/{len(Q[0]|Q[1])} shared-body inequality fan.')
m=D['target'];g=m['module'];E0=fan(g);r=g['reader'];h=g['hub'];p,q=g['ports']
F=set(map(tuple,m['frame']));H=set(map(tuple,m['missing']));U=set(range(10))
def exists_clique(A,n,G):
    if n==0:return True
    if len(A)<n:return False
    a=min(A)
    return exists_clique({v for v in A-{a} if e(a,v)in G},n-1,G)or exists_clique(A-{a},n,G)
def has_path(V,F,a,b):
    S={a};Q=[a]
    for u in Q:
        for v in V-S:
            if e(u,v)in F:
                S.add(v);Q.append(v)
    return b in S
assert F==K(U)-H
G=F.copy();V=U.copy();L=set()
for T,mm in zip((m['left'],m['right']),m['maps']):
    M={int(x):v for x,v in mm.items()}
    assert set(M)==set(range(14)) and len(set(M.values()))==14
    assert set(M.values())&V==set(T)|{0}
    assert (M[h],M[p],M[q])==tuple(T) and M[r]==0
    G|={e(M[a],M[b])for a,b in E0[0]|E0[1]}
    priv=set(M.values())-U
    for j in T[1:]:
        Q0=[{e(M[a],M[b])for a,b in E}for E in E0]
        assert any(has_path(priv|{T[0],j},Q,T[0],j)for Q in Q0)
    V|=set(M.values());L|={e(T[0],a)for a in T[1:]}
assert L==H and G==set(map(tuple,m['edges'])) and V==set(range(30)) and len(G)==165
assert not exists_clique(V,9,G)
w=m['word10'];assert len(w)==30 and len(set(w))==10 and all(w[a]!=w[b]for a,b in G)
print('Exact ten on 30/165 by four forced nonedges; whole two-layer geometry unverified.')
