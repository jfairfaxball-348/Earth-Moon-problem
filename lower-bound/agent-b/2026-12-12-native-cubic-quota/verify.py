"""Independent verification of literal cubic quota assemblies and their apertures."""
from collections import Counter
from itertools import combinations
from pathlib import Path
from rotation_replay import edge,verify_pages
import base64,json,zlib

def E(q):
    return {edge(*f)for f in q}
def K(s):
    return E(combinations(s,2))
def plane(d):
    A=verify_pages(d)
    assert A[0]|A[1]==E(d['edges'])
    assert len(A[0]|A[1])==len(d['edges'])
    return A
def valid(w,X,n,k):
    assert len(w)==n and set(w)==set(range(k)) and all(w[a]!=w[b]for a,b in X)
def verify_aperture(d,h,key,roots):
    n=d['n']
    A=E(d['pages'][h])|{(u,n)for u in roots}
    v=dict(n=n+1,pages=[sorted(A),[]],rot=[d[key],[[]for _ in range(n+1)]])
    assert verify_pages(v)==[A,set()]
def core(d,k):
    U=set(range(d['n']));A=E(d['edges'])
    while U:
        degree=Counter(v for f in A if set(f)<=U for v in f)
        W={u for u in U if degree[u]>=k}
        if W==U:return len(U)
        U=W
    return 0

def mount(d,tiles):
    M=[dict(a)for a in d['tile_maps']]
    assert len(M)==len(tiles)
    Q=[set(),set()];C=Counter(v for q in M for v in q.values())
    assert set(C)==set(range(d['n']))
    for tile,q in zip(tiles,M):
        n=tile['n']
        R=tile.get('roots',tile.get('root_triangle'))
        assert set(q)==set(range(n)) and len(set(q.values()))==n
        assert all(C[q[u]]==(2 if u in R else 1)for u in q)
        for h,p in enumerate(tile['pages']):
            Q[h]|={edge(q[u],q[v])for u,v in p}
    assert Q==[E(p)for p in d['native_base']]
    A=plane(d)
    assert Q[0]|Q[1]<=A[0]|A[1] and all(Q[h]<=A[h]for h in (0,1))
    return A,Q,M,C

raw=json.loads(Path(__file__).with_name('certificates.json').read_text())
D=json.loads(zlib.decompress(base64.b64decode(raw['packed'])))
for d in D['small']:
    tiles=d['tile_records']
    for t in tiles:
        P=plane(t);H=P[0]|P[1];n=t['n'];R=set(t['root_triangle']);S=set(range(n))-R
        assert K(R)<=P[0] and not any(set(f)&R and set(f)&S for f in P[0])
        verify_aperture(t,1,'apex_rotation',R)
        if n==11:
            assert K(S)<=H
            assert all(sum(r in f and bool(set(f)&S) for f in H)==3 for r in R)
            valid(t['word9'],H,n,8)
        else:
            T=set(t['body_hubs']);F=S-T
            assert len(T)==6 and len(F)==5 and K(T)|{edge(u,v)for u in T for v in F}<=H
            U={f for f in H if set(f)<=F}
            assert len(U)==5 and all(sum(u in f for f in U)==2 for u in F)
            valid(t['word9'],H,n,9)
    A,Q,M,C=mount(d,tiles)
    k=9 if any(t['n']==14 for t in tiles) else 8
    valid(d['word9']if k==9 else d['word8'],A[0]|A[1],d['n'],k)
    if k==9:assert core(d,9)==59
    else:
        assert d['n']==38 and len(A[0]-Q[0])==20 and A[1]==Q[1]
        supplied=set().union(*(E(F)for a,b,F in d['seams']))
        assert A[0]-Q[0]<=supplied
    print(d['n'],len(d['edges']),'literal native chart, exact',k,'colours.')

t=D['large']['panel']
A=plane(t);R=set(t['roots']);B=set(range(t['body_size']))
assert (t['n'],len(B))==(56,53)
assert all(E(p)=={f for f in A[h]if set(f)<=B}for h,p in enumerate(t['old_split']))
for h in (0,1):verify_aperture(t,h,f'coface{h}',R)
H={f for f in A[0]|A[1] if set(f)<=B}
assert len(H)==296 and all(sum(v in f for f in H)>=9 for v in B)
assert sorted(sum(r in f and bool(set(f)&B)for f in A[0]|A[1])for r in R)==[2,3,3]
assert K(R)<=A[0]
old=K(range(2,9))-{(7,8)}
old|=K([8,*range(9,15)])-{(8,9)}
old|={(7,9),(0,1)}|{(u,v)for u in (0,1)for v in range(2,15)}
assert old<=H and len(old)==68
valid(t['word9'],A[0]|A[1],56,9)
for d in D['large']['assemblies']:
    P,Q,M,C=mount(d,[t]*len(d['tile_maps']))
    added=[set(),set()];J=E(d['seams']);L=set()
    assert all(sum(u in f for f in J)==3 for u in range(len(M)))
    for a,b in J:
        assert len(set(M[a].values())&set(M[b].values()))==1
    for a,b,h,f in d['added']:
        assert (a,b)in J and (a,b)not in L
        X={M[a][u] for u in B};Y={M[b][u]for u in B}
        assert len(set(f)&X)==len(set(f)&Y)==1
        added[h].add(edge(*f));L.add((a,b))
    assert L==J and all(P[h]-Q[h]==added[h] for h in (0,1))
    valid(d['word9'],P[0]|P[1],d['n'],9)
    assert d['n']==core(d,9)
    print(d['n'],len(d['edges']),'exactly nine, all vertices in nine-core, all',len(J),'seams have actual additional contacts.')
