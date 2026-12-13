"""Minimum native phase complements, exact colour sides and actual coalescences."""
from pathlib import Path
from itertools import combinations
import gzip,base64,json
from rotcheck import e,planar_rotation
D=json.loads(gzip.decompress(base64.b64decode(Path(__file__).with_name('minimal.b64').read_bytes())))
def Q(d):return [set(map(tuple,p))for p in d['pages']]
def geom(d):
    A=Q(d);n=d['n'];assert len(A)==2 and not A[0]&A[1] and sum(map(len,A))>=1
    for p,r in zip(A,d['rot']):
        assert all(0<=x<y<n for x,y in p);planar_rotation(n,p,r)
    return set.union(*A)
def valid(d,F,w,k=9):assert len(w)==d['n'] and all(0<=u<k for u in w)and all(w[u]!=w[v]for u,v in F)
def nog(V,F,k):
    A={u:set()for u in V}
    for u,v in F:A[u].add(v);A[v].add(u)
    C=next(a for j in range(k,0,-1)for a in combinations(sorted(V),j)if all(e(u,v)in F for u,v in combinations(a,2)))
    W=dict(zip(C,range(len(C))))
    def go(U):
        if not U:return True
        L={u:set(range(k))-{W[v]for v in A[u]&W.keys()}for u in U}
        u=min(U,key=lambda u:(len(L[u]),-len(A[u]),u))
        for p in sorted(L[u]):
            W[u]=p
            if go(U-{u}):return True
            del W[u]
        return False
    assert not go(set(V)-W.keys())
verified=set()
def tile(d):
    F=geom(d);valid(d,F,d['word9']);assert d['n']==17 and len(F)==70
    O=d['old_body'];V=set(range(11));E=set(map(tuple,O['edges']));G=d['groups'];Hs=d['holes'];U=set(sum(G,[]))
    assert {p for p in F if set(p)<=V}==E and len(E)==50
    assert U==set(range(11,17)) and not any(set(p)<=U for p in F)
    phase={int(u):int(h)for u,h in d['port_owners'].items()}
    assert set(phase)==U
    for u,h in phase.items():
        assert all(u not in p for p in d['pages'][1-h])and any(u in p for p in d['pages'][h])
    for G0,a in zip(G,Hs):
        assert len(G0)==3 and {u for u in V if any(e(u,v)in F for v in G0)}==V-{a}
    k=frozenset(E);valid(O,E,O['word9'])
    if k not in verified:nog(V,E,8);verified.add(k)
    a,b=Hs;w=d['armed_word'];valid(d,F,w)
    assert all(len({w[u]for u in q})==1 for q in G)
    if a==b:
        assert w[G[0][0]]==w[G[1][0]] and d['armed_mode']=='equal-only'
        nog(V-{a},{p for p in E if a not in p},7)
    else:
        assert w[G[0][0]]!=w[G[1][0]] and d['armed_mode']=='different-only'
    if 'aux'in d:
        for p,h in zip(Q(d),d['aux']):
            assert tuple(h)not in p
        # Actual full planar auxiliary rotations can be supplied separately.
    return F,phase
for d in D['charts']:
    A,B=d['parents'];F0,U=tile(A);F1,V=tile(B)
    assert A['armed_mode']=='equal-only' and B['armed_mode']=='different-only'
    M=d['base_map'];assert len(M)==len(set(M))==B['n']
    ob=set(range(A['n']))&set(M)-set(sum(A['groups'],[]))
    assert len(ob)==int(d['oldshare']is not None)
    if ob:assert ob=={A['holes'][0]} and M[d['oldshare']]==A['holes'][0]
    assert {frozenset(M[u]for u in x)for x in B['groups']}=={frozenset(x)for x in A['groups']}
    phase={1^V[u]^U[M[u]]for u in V};assert len(phase)==1
    h=next(iter(phase));S=Q(A);T=Q(B);T=T[::-1]if h else T
    L=[p|{e(M[u],M[v])for u,v in q}for p,q in zip(S,T)]
    groups=A['groups']
    if d['folded']:
        a,b,J=d['folded'];Z={u:u for u in range(len(J))}
        for q in (a,b):
            if q is not None:
                u,v=q;assert any({u,v}<=set(r)for r in groups);Z[v]=u
        assert all((J[u]==J[v])==(Z[u]==Z[v])for u,v in combinations(range(len(J)),2))
        L=[{e(J[u],J[v])for u,v in q}for q in L]
        groups=[sorted({J[v]for v in r})for r in groups]
    assert groups==d['groups'] and L==Q(d)
    F=geom(d);valid(d,F,d['word9'])
    # Opposite required hue relations survive any within-group coalescence.
    print('Native minimum phase counterpart',d['n'],len(F),list(map(len,groups)),'common old',len(ob))
