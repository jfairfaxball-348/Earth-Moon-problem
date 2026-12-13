"""Portable certificate for Sulanke four-reference routers and their actual mixed splices."""
from itertools import product,combinations
from pathlib import Path
from rotcheck import e,planar_rotation
import gzip,base64,json
D=json.loads(gzip.decompress(base64.b64decode((Path(__file__).parent/'cert.b64').read_bytes())))
def P(d):return [set(map(tuple,p))for p in d['pages']]
def geometry(d):
    n=d['n'];Q=P(d);R=d['rot']
    assert len(Q)==len(R)==2 and not Q[0]&Q[1]
    for q,r in zip(Q,R):
        assert all(0<=u<v<n for u,v in q);planar_rotation(n,q,r)
    return set.union(*Q)
def proper(q,n,F):assert len(q)==n and set(q)==set(range(9))and all(q[u]!=q[v]for u,v in F)
def project(d):
    F=geometry(d);n=d['n'];H=d['hubs'];R=d['rim'];C=d['refs'];g=tuple(d['hold']);V=set(H+R)
    assert len(H)==6 and len(R)==5 and len(V)==11 and V|set(C)==set(range(n)) and len(set(C))==n-11
    F0={e(u,v)for u,v in combinations(H,2)}|{e(u,v)for u,v in product(H,R)}
    rim={g for g in F if set(g)<=set(R)}
    assert len(rim)==5 and all(sum(v in t for t in rim)==2 for v in R)
    assert {g for g in F if set(g)<=V}==F0|rim and g in F
    todo={R[0]};old=set()
    while todo:
        t=todo.pop()
        old.add(t)
        todo|={v for g in rim if t in g for v in g}-old
    assert old==set(R)
    G=F-{g};Q={}
    for w in product(range(6,9),repeat=5):
        if tuple(dict.fromkeys(w))!=(6,7,8):continue
        Y=dict(zip(R,w))|dict(zip(H,range(6)))
        if any(Y[u]==Y[v]for u,v in rim):continue
        L=[set(range(9))-{Y[v]for v in V if e(u,v)in G}for u in C]
        for Z in product(*[sorted(x)for x in L]):
            A=Y|dict(zip(C,Z));q=[A[i]for i in range(n)]
            if any(q[u]==q[v]for u,v in G):continue
            proper(q,n,G)
            code=''.join(str(int(q[u]>=6))for u in C)+str(int(q[g[0]]==q[g[1]]))
            Q.setdefault(code,q)
    if 'precise_modes'in d:
        assert set(Q)==set(d['precise_modes'])
        for mode,w in d['precise_modes'].items():
            proper(w,n,G);assert mode==''.join(str(int(w[u]>=6))for u in C)+str(int(w[g[0]]==w[g[1]]))
    live={s[:-1]for s in Q if s[-1]=='0'}
    assert live
    return Q,live
def slot_owner(d):
    g=tuple(d['hold']);T=P(d);j=next(i for i,p in enumerate(T)if g in p);T[j].remove(g)
    return j,T
def audit(d):
    F=geometry(d);proper(d['word9'],d['n'],F)
    A,B=d['A'],d['B'];a,g=slot_owner(A);b,h=slot_owner(B)
    if a!=b:h=h[::-1]
    J=d['mapping'];F1=[u|{e(J[x],J[y])for x,y in v}for u,v in zip(g,h)]
    assert d['page']==a and len(J)==len(set(J))==B['n']
    U=set(A['hold'])&set(J)
    assert set(range(A['n']))&set(J)==U and len(U)==1
    s=next(iter(U));x=next(u for u in A['hold']if u!=s);z=next(u for u in B['hold']if J[u]!=s)
    assert s in {J[u]for u in B['hold']}
    br=e(x,J[z]);assert br==tuple(d['held']);F1[a].add(br)
    assert F1==P(d)
    W,_=project(A);Z,_=project(B)
    k=J.index(s);G={}
    for u,v in product(W,Z):
        if u[-1]==v[-1]=='1':continue
        w,q=W[u],Z[v];before=dict(enumerate(w));M={q[k]:w[s]}
        if q[z]!=q[k]:M[q[z]]=next(i for i in range(9)if i not in {w[s],w[x]})
        M.update(zip(sorted(set(range(9))-M.keys()),sorted(set(range(9))-set(M.values()))))
        before.update({t:M[q[i]]for i,t in enumerate(J)})
        word=[before[i]for i in range(d['n'])]
        proper(word,d['n'],F)
        G.setdefault((u[:-1],v[:-1]),word)
    # Conversely a global word restricts to two local checked words; the end
    # bridge forbids both equalities. No stronger cross constraints appear.
    if 'joined_pairs'in d:assert len(G)==d['joined_pairs']
    print('Mixed literal router',d['n'],len(F),'pages',list(map(len,P(d))),'traffic pairs',len(G))
for d in D['local']:
    F=geometry(d);W,V=project(d)
    print('Native four-reference router',d['n'],len(F),'pages',list(map(len,P(d))),'held language',','.join(sorted(W)),'surviving',','.join(sorted(V)))
for d in D['mixed']:audit(d)
