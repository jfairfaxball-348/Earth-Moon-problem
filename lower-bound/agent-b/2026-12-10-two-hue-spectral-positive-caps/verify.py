"""Independent exact replay of the positive transfer over a two-hue spectrum."""
from base64 import b64decode
from functools import lru_cache
from gzip import decompress
from itertools import combinations,product
from pathlib import Path
import json
from rotation import e,rotation

def get(name):return json.loads(decompress(b64decode(Path(__file__).with_name(name).read_bytes())))
D=get('certificate.json.gz.b64');H=D['cap'];A=D['base']
def sphere(q):
    assert len(q['pages'])==len(q['rot'])==2
    G=[]
    for es,rot in zip(q['pages'],q['rot'],strict=True):
        assert len(rot)==q['n']
        E=set(map(tuple,es));assert len(E)==len(es)
        rotation(rot,E);G.append(E)
    assert not G[0]&G[1]
    return G
def proper(w,E,n):
    assert len(w)==n and all(type(c)is int and 0<=c<9 for c in w)
    assert all(w[u]!=w[v]for u,v in E)
def state(w,flags):return sum((w[u]==w[v])<<i for i,(u,v)in enumerate(flags))
HP=sphere(H);HE=HP[0]|HP[1];r,t,l=[H[k]for k in ('root','well','leaf')];F=H['flags']
assert H['n']==11 and len(HE)==43 and F[2]==[r,l]
assert HE==set(combinations(range(10),2))-{e(*p)for p in F[:2]+[[r,t]]}|{e(t,l)}
assert len(set(u for p in F[:2]+[[r,t]]for u in p))==6
assert len(H['words'])==7 and set(map(int,H['words']))=={0,1,2,3,5,6,7}
for k,w in H['words'].items():
    proper(w,HE,11);assert state(w,F)==int(k)
# Each 9-word on the ten-site cap crown needs at least one monochromatic
# omitted pair. If r=l, the real edge t-l makes the release omission cold,
# so at least one of the other two positive comparisons is compulsory.

AP=sphere(A);AE=AP[0]|AP[1];assert A['n']==20 and len(AE)==107
V=set(range(18));B={e for e in AE if set(e)<=V}
C=[set(U)for U in A['contacts']]
assert len(B)==85 and len(C[0])==13 and len(C[1])==9 and C[0]|C[1]==V
assert AE==B|{(u,18+i)for i,T in enumerate(C)for u in T}
S=[V-T for T in C];assert list(map(len,S))==[5,9] and not S[0]&S[1]
comp=[sum(1<<u for u in V-{v} if e(u,v)not in B)for v in sorted(V)]
@lru_cache(None)
def classes(U):
    if not U:return ()
    a=U&-U;v=a.bit_length()-1;T=U^a
    return (a,)+tuple(a|s for s in classes(T&comp[v]))+classes(T)
allmask=(1<<18)-1;K=classes(allmask)
opts=[sorted((k for k in K if k>>u&1),key=int.bit_count,reverse=True)for u in sorted(V)]
max_class=max(map(int.bit_count,K))
@lru_cache(None)
def colour(U,k):
    if not U or U.bit_count()<=k:return True
    if U.bit_count()>k*max_class:return False
    u=min((v for v in V if U>>v&1),key=lambda a:(comp[a]&U).bit_count())
    return any(colour(U^s,k-1)for s in opts[u]if U&s==s)
assert not colour(allmask,8)
def from_mask(mask):return tuple(u for u in sorted(V)if mask>>u&1)
I=[classes(sum(1<<u for u in T))for T in S]
P={(from_mask(x),from_mask(y))for x,y in product(*I)if colour(allmask^x^y,7)}
assert len(P)==127
W={}
for key,w in A['words'].items():
    p=tuple(tuple(map(int,k.split(',')))for k in key.split(':'))
    for i,T in enumerate(p):
        assert T==tuple(u for u in sorted(V)if w[u]==w[18+i])
    assert w[18]!=w[19]
    proper(w,AE,20);W[p]=w
assert set(W)==P
# Both probe colours must occur in the donor, and must be different
# (same hue would be absent on all 18 vertices). Exact pairs follow by
# deleting their prescribed classes and independently testing seven.
S0=[(frozenset(x),frozenset(y))for x,y in P]
I0={(a,b)for a,b in S0 if not any(x<=a and y<=b and (x,y)!=(a,b)for x,y in S0)}
assert len(I0)==49 and I0=={(frozenset(a),frozenset(b))for a,b in D['antichain']}
assert sum(len(a)==len(b)==1 for a,b in I0)==10

Q=[p.copy()for p in AP];n=D['n'];used=set(range(20));maps=[]
expected=[[18+i,u]for i,s in enumerate(S)for u in sorted(s)]
assert D['ports']==expected and len(expected)==14
for p,R,O in zip(expected,D['maps'],D['flags'],strict=True):
    M={int(i):u for i,u in R.items()};maps.append(M)
    assert set(M)==set(range(11)) and len(set(M.values()))==11
    assert set(M.values())&used==set(p) and [M[r],M[l]]==p
    assert O==[[M[u],M[v]]for u,v in F[:2]]
    used.update(M.values())
    for h,E in enumerate(HP):Q[h]|={e(M[u],M[v])for u,v in E}
assert Q==sphere(D) and len(Q[0]|Q[1])==709 and n==146 and used==set(range(n))
for profile,b in W.items():
    old=b.copy();w=old+[-1]*(n-20)
    for j,([mark,site],M) in enumerate(zip(expected,maps,strict=True)):
        on=site in profile[mark-18]
        z=5+(j%2)if on else 0
        c=H['words'][str(z)]
        rename={c[i]:old[M[i]]for i in (r,l)}
        assert len(rename)==len(set(rename.values()))
        rename.update(zip(sorted(set(range(9))-rename.keys()),sorted(set(range(9))-set(rename.values())),strict=True))
        for u,v in M.items():
            assert w[v]in(-1,rename[c[u]])
            w[v]=rename[c[u]]
        assert state(w,D['flags'][j])==z%4
    proper(w,Q[0]|Q[1],n)
# Arbitrary additional active cells are handled by choosing a compatible
# cap word from the complete seven-mode table. Thus the minimal exact
# activation profiles are completely described by the original antichain.

cut={tuple(p)for p in D['cut']}
assert cut==set(product((3,16),(0,1,2,6,9)))|set(product((5,),(4,12,13,15)))|set(product((8,17),(1,6,9)))
L={frozenset(product(a,b))for a,b in I0};assert all(cut&q for q in L)
@lru_cache(None)
def hit(C,k):
    if not C:return True
    if k<=0:return False
    q=min(C,key=len)
    return any(hit(frozenset(a for a in C if c not in a),k-1)for c in q)
assert not hit(frozenset(L),len(cut)-1)
print(n,len(Q[0]|Q[1]),'exact donor profiles',len(P),'minimal activation profiles',len(I0),
      'minimum cross-conflict pairs',len(cut))
