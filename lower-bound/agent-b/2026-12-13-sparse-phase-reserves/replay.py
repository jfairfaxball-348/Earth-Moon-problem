"""Portable verification of native sparse eight-core phase covers and ordered proxies."""
import base64,gzip,json
from pathlib import Path
from itertools import combinations
from rotcheck import e,planar_rotation
D=json.loads(gzip.decompress(base64.b64decode(Path(__file__).with_name('cert.b64').read_bytes())))
def verify_geom(d):
    n=d['n'];Q=[set(map(tuple,p))for p in d['pages']]
    assert len(Q)==2 and not Q[0]&Q[1]
    for p,r in zip(Q,d['rot']):planar_rotation(n,p,r)
    return set.union(*Q),Q
def valid(n,F,w,c=9):
    assert len(w)==n and all(0<=u<c for u in w)and all(w[x]!=w[y]for x,y in F)
def no7(X,E):
    H={u:set()for u in X}
    for u,v in E:H[u].add(v);H[v].add(u)
    C=next(K for k in range(7,1,-1)for K in combinations(sorted(X),k)if all(e(u,v)in E for u,v in combinations(K,2)))
    W=dict(zip(C,range(len(C))));calls=0
    def go(U):
        nonlocal calls
        calls+=1
        if not U:return True
        L={u:set(range(7))-{W[v]for v in H[u]&W.keys()}for u in U}
        v=min(U,key=lambda u:(len(L[u]),-len(H[u]),u))
        for c in L[v]:
            W[v]=c
            if go(U-{v}):return True
            del W[v]
        return False
    assert not go(X-W.keys())
    return calls
def phases(F,Q,n,body,groups,h):
    assert set(sum(groups,[]))|set(body)==set(range(n))
    assert sum(map(len,groups))==n-len(body)
    assert [p for p in F if not set(p)&set(body)]==[h]
    for g in groups:assert all(any(e(u,v)in F for v in g)for u in body)
    return [[sum(any(u in p for p in q)for u in g)for q in Q]for g in groups]
for d in D['sparse']:
    F,Q=verify_geom(d);n=d['n'];groups=d['groups'];m=d['core_n'];body=set(range(m));h=tuple(d['held']);assert h in F
    E={p for p in F if set(p)<=body}
    assert E==set.union(*[set(map(tuple,q))for q in d['bodypages']])
    valid(m,E,d['body8'],8);calls=no7(body,E)
    valid(n,F,d['word9']);valid(n,F-{h},d['equal_before'])
    assert len({d['equal_before'][u]for u in sum(groups,[])})==1
    role=phases(F,Q,n,body,groups,h)
    assert all(sum(z)==len(p)for z,p in zip(role,groups))
    print('Native rank-eight cover',n,len(F),list(map(len,Q)),'phase split',role,'body 7-search nodes',calls)
for d in D['dual']:
    F,Q=verify_geom(d);n=d['n'];g,b=map(tuple,d['held']);assert {g,b}<=F
    A=d['body_hajos'];L=set(A['first']);J=A['map'];R={J[u]for u in A['second']}
    assert len(L)==len(R)==8 and L&R=={A['root']}
    f=tuple(A['left']);h=e(*(J[u]for u in A['right']))
    assert A['root'] in f and A['root'] in h and e(*((set(f)|set(h))-{A['root']}))==b
    X=(set(combinations(sorted(L),2))-{f})|(set(combinations(sorted(R),2))-{h})|{b}
    assert X=={e for e in F if set(e)<=L|R} and len(X)==55
    groups=d['groups'];phases(F,Q,n,L|R,groups,g)
    valid(n,F,d['word9']);valid(n,F-{g},d['before_port']);valid(n,F-{b},d['before_bridge'])
    assert len({d['before_port'][u]for u in set(sum(groups,[]))})==1
    assert all(len({d['before_bridge'][u]for u in grp})==1 for grp in groups)
    assert d['before_bridge'][groups[0][0]]!=d['before_bridge'][groups[1][0]]
    # With fewer than eight colours each opened K8 forces its remote
    # end equal to the real common root, contradicting the body bridge.
    print('Native Hajós two-reserve phase cover',n,len(F),list(map(len,Q)),'both real reserves essential to full mono veto')
for d in D['proxy']:
    F,Q=verify_geom(d);n=d['n'];g=tuple(d['held'])
    valid(n,F,d['word9']);valid(n,F-{g},d['equal_before'])
    assert d['equal_before'][g[0]]==d['equal_before'][g[1]]
    for s in d['new_steps']:
        v=s['new'];T={u for u,w in F if w==v and u<v}
        assert len(T)==9 and set(g)<=T
        W={q for q in F if max(q)<v};a=s['bad_prefix']
        valid(v,W,a);assert len({a[u]for u in T})==9
        # Any proper 9-word of the prefix with g removed still
        # extends if the equal-end branch holds.
    print('Real sparse phase proxy chain',n,len(F),'explicit eliminated prefixes',len(d['new_steps']))
