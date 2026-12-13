"""Three geometric reserve slots of opposite signs: exact six-label boundary proof."""
from pathlib import Path
from itertools import product,combinations
import gzip,base64,json
from rotcheck import e,planar_rotation
d=json.loads(gzip.decompress(base64.b64decode(Path(__file__).with_name('cert.b64').read_bytes())))
def Q(z):return [set(map(tuple,p))for p in z['pages']]
def check(z):
    T=Q(z);assert len(T)==2 and not T[0]&T[1]
    for p,r in zip(T,z['rot']):planar_rotation(z['n'],p,r)
    return set.union(*T)
def valid(F,w):assert set(w)<=set(range(9))and all(w[u]!=w[v]for u,v in F)
def norm(w):
    A={};return tuple(A.setdefault(x,len(A))for x in w)
def oral(z):
    F=check(z);d=z['source'];r=check(d);M=z['fold'];m=d['old_body']['n'];n=z['n'];L=z['ports']
    assert len(M)==d['n'] and set(M)==set(range(n)) and F=={e(M[u],M[v])for u,v in r}
    assert [sorted({M[u]for u in g})for g in d['groups']]==[sorted(L[:2]),sorted(L[2:])]
    H=set(range(m));assert [M[i]for i in range(m)]==list(range(m))
    U={u for u in H if sum(u in p for p in F if set(p)<=H)==m-1};V=H-U
    assert m==11 and len(U)==6 and len(V)==5 and len(L)==len(set(L))==4
    assert all((e(u,v)in F)for u,v in combinations(sorted(H),2)if u in U or v in U)
    T={p for p in F if set(p)<=V};assert len(T)==5 and all(sum(u in f for f in T)==2 for u in V)
    assert d['holes'][0]==d['holes'][1] if d['armed_mode']=='equal-only' else d['holes'][0]!=d['holes'][1]
    for g,x in zip((L[:2],L[2:]),d['holes']):assert {u for u in H if any(e(u,v)in F for v in g)}==H-{x}
    assert all(u in H or v in H for u,v in F)
    g=tuple(z['reserve']);assert g==e(L[0],L[2])and g not in F
    for q,r in zip(Q(z),z['aug']):planar_rotation(n,q|{g},r)
    H0=sorted(U);V0=sorted(V);P={}
    for w in product(range(6,9),repeat=5):
        if tuple(dict.fromkeys(w))!=(6,7,8):continue
        A=dict(zip(H0,range(6)))|dict(zip(V0,w))
        if any(A[u]==A[v]for u,v in T):continue
        X=[set(range(9))-{A[x]for x in H if e(x,v)in F}for v in L]
        for b in product(*[sorted(p)for p in X]):
            W=A|dict(zip(L,b));w0=[W[u]for u in range(n)];valid(F,w0)
            P.setdefault(norm(b),w0)
    assert set(P)=={tuple(map(int,k))for k in z['modes']}
    # Exactly the stated reserve requirement when both groups are mono.
    for K in P:
        if K[0]==K[1]and K[2]==K[3]:assert (K[0]==K[2])==(d['armed_mode']=='equal-only')
    return P
def parts(n,q=()):
    if len(q)==n:yield q;return
    for i in range(max(q,default=-1)+2):yield from parts(n,q+(i,))
Z=d['sources'];M=d['maps'];T=[oral(z)for z in Z];n=d['n'];assert len(M)==len(Z)==3
Q0=[set(),set()]
for i,(z,m) in enumerate(zip(Z,M)):
    L=z['ports'];j=(i+1)%3
    assert [m[u]for u in L]==[i,i+3,j,j+3]
    assert len(m)==len(set(m))==z['n']
    for h,p in enumerate(Q(z)):Q0[h].update(e(m[u],m[v])for u,v in p)
assert set(sum(M,[]))==set(range(n)) and Q0==Q(d)
F=check(d);O=set();states=set()
for w in parts(6):
    if not all(norm([w[m[u]]for u in z['ports']])in P for z,m,P in zip(Z,M,T)):continue
    O.add(w);states.add(sum((w[i]==w[i+3])<<i for i in range(3)))
assert states==set(range(7)) and len(O)==d['partitions']==165
assert set(d['word_by_mask'])==set(map(str,states))
for k,w in d['word_by_mask'].items():
    valid(F,w);assert int(k)==sum((w[i]==w[i+3])<<i for i in range(3))
print('Native ternary NAND on three disjoint actual comparisons',n,len(F),list(map(len,Q(d))),'165 partitions and seven active masks')
