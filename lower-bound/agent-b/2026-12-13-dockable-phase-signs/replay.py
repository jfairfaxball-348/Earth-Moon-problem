"""Minimum native phase complements, exact colour sides and actual coalescences."""
from pathlib import Path
from itertools import combinations
import gzip,base64,json
from rotcheck import e,planar_rotation
D=json.loads(gzip.decompress(base64.b64decode(Path(__file__).with_name('cert.b64').read_bytes())))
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
def flags_word(d):
    n=d['n'];E=geom(d);L=d['groups'];assert len(L)==2 and all(len(t)==2 for t in L)
    assert len(set(sum(L,[])))==4 and not {tuple(g)for g in L}&E
    assert set(d['modes'])=={'0','1','2'}
    for k,w in d['modes'].items():
        valid(d,E,w)
        assert int(k)==sum(1<<i for i,(a,b)in enumerate(L)if w[a]==w[b])
    return E,L
for d in D['docks']:
    F,L=flags_word(d);a,b=d['parents'];M=d['base_map'];Q0=d['fold_map'];h=d['flip']
    _,O=tile(a);_,P=tile(b)
    assert a['armed_mode']=='equal-only' and b['armed_mode']=='different-only'
    assert all(O[M[u]]!=P[u]^h for u in P)
    assert {frozenset(M[u]for u in g)for g in b['groups']}=={frozenset(g)for g in a['groups']}
    assert d['coalescences']==[[next(u for u in g if u in f)for f in a['aux']]for g in a['groups']]
    assert len(M)==len(set(M))==b['n']
    assert set(range(a['n']))|set(M)==set(range(len(Q0))) and set(Q0)==set(range(d['n']))
    assert all(Q0[u]==Q0[v]for u,v in d['coalescences'])
    assert all(len({Q0[u]for u in g})==2 for g in a['groups'])
    assert [sorted({Q0[u]for u in g})for g in a['groups']]==L
    A0=Q(a);B0=Q(b);B0=B0[::-1]if h else B0
    U=[{e(Q0[u],Q0[v])for u,v in p}|{e(Q0[M[u]],Q0[M[v]])for u,v in q}for p,q in zip(A0,B0)]
    assert F==set.union(*U) and all(p<=q for p,q in zip(Q(d),U))
    for src in (a,b):
        for p,f,r in zip(Q(src),src['aux'],src['aux_rot']):
            planar_rotation(src['n'],p|{tuple(f)},r)
    print('Native two-by-two opposed sign NAND',d['n'],len(F),list(map(len,Q(d))),L)
for d in D['thin']:
    F,L=flags_word(d);a=d['source'];M=d['source_labels'];E=geom(a);B0=d['clique_support'];B1=set(d['full_cover_body'])
    assert len(M)==len(set(M))==d['n']
    assert {e(M[u],M[v])for u,v in F}<=E
    assert len(B0)==8 and set(combinations(sorted(B0),2))<=F
    assert all(any(e(v,u)in F for u in K)for v in B0 for K in L)
    G={q for q in F if set(q)<=B1}
    assert all(any(e(v,u)in F for u in sum(L,[]))for v in B1)
    nog(B1,G,8)
    # Distinct monochromatic colours are forbidden by the K8, equal
    # monochromatic colours by the rank-nine full cover body.
    print('Native pruned opposed-sign NAND',d['n'],len(F),list(map(len,Q(d))),L)
