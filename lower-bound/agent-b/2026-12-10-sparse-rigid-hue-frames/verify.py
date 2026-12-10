"""Standard-library replay of donor rigidity and exact native mark spectra."""
from base64 import b64decode
from functools import lru_cache
from gzip import decompress
from itertools import combinations,product
from pathlib import Path
import json
from rotation import e,rotation

def data(name):
    return json.loads(decompress(b64decode(Path(__file__).with_name(name+'.json.gz.b64').read_bytes())))

def sphere(Z):
    assert len(Z['pages'])==len(Z['rot'])==2
    P=[]
    for Q,R in zip(Z['pages'],Z['rot'],strict=True):
        assert len(R)==Z['n']
        F=set(map(tuple,Q));assert len(Q)==len(F)
        rotation(R,F);P.append(F)
    assert not P[0]&P[1]
    return P[0]|P[1]

def proper(w,E,n):
    assert len(w)==n and all(type(c)is int and 0<=c<9 for c in w)
    assert all(w[u]!=w[v]for u,v in E)

X=data('two');Y=data('three');Z=Y['source']
F=sphere(X);G=sphere(Z);assert F<G
assert X['n']==21 and len(F)==104 and list(map(len,X['pages']))==[52,52]
assert Z['n']==22 and len(G)==113 and list(map(len,Z['pages']))==[55,58]
assert Z['base']==X
V=set(range(19));marks=[19,20,21]
assert X['marks']==marks[:2] and marks[:2]==list(range(19,21))
B={e for e in F if e[1]<19};assert len(B)==85
S=[{u for u in V if (u,m)not in F}for m in marks[:2]]
assert [len(s)for s in S]==[7,12] and not S[0]&S[1] and S[0]|S[1]==V
assert e(*marks[:2])not in F
add=sorted({u for u,v in G-F if v==21})
assert add==[0,12,13,14,16,17,18,19,20] and G-F=={(u,21)for u in add}
S.append(V-set(add))
C=[sum(1<<u for u in V if u!=v and e(u,v)not in B)for v in sorted(V)]
@lru_cache(None)
def independent(U):
    if not U:return ()
    a=U&-U;v=a.bit_length()-1;T=U^a
    return (a,)+tuple(a|s for s in independent(T&C[v]))+independent(T)
f=(1<<19)-1
Q=independent(f);mx=max(map(int.bit_count,Q))
assert mx==3
A=[sorted((s for s in Q if s>>v&1),key=int.bit_count,reverse=True)for v in sorted(V)]
@lru_cache(None)
def colour(U,k):
    if U.bit_count()<=k:return True
    if U.bit_count()>k*mx:return False
    v=min((u for u in V if U>>u&1),key=lambda u:(C[u]&U).bit_count())
    return any(colour(U^s,k-1)for s in A[v]if s&U==s)
assert not colour(f,8)
assert all(not colour(f^(1<<u)^(1<<v),7)for u,v in combinations(sorted(V),2))
# Every nine-colouring has all nine classes and at most one singleton.
# With 19 sites and alpha three, class sizes are either 2^8,3 or 1,2^6,3^2.
# It follows that k named distinct hues use at least 2k-1 original sites.
passed=[independent(sum(1<<u for u in s))for s in S]
P={(a,b)for a,b in product(*passed[:2])if not a&b and colour(f^a^b,7)}
P2=set()
for j,w in X['words'].items():
    proper(w,F,21)
    r=tuple(sum(1<<u for u in V if w[u]==w[m])for m in marks[:2])
    assert all(r) and not r[0]&r[1] and w[19]!=w[20]
    P2.add(r)
assert len(P)==len(P2)==595 and P==P2
assert [len({r[i]for r in P})for i in (0,1)]==[17,49]
assert min(a.bit_count()+b.bit_count()for a,b in P)==3
P3={(a,b,c)for a,b in P for c in passed[2]if not (a|b)&c and colour(f^a^b^c,6)}
assert len(P3)==8063
ret={(a,b)for a,b,c in P3}
assert len(ret)==569
assert min(a.bit_count()+b.bit_count()+c.bit_count()for a,b,c in P3)==5
w=Z['word'];proper(w,G,22)
assert tuple(sum(1<<u for u in V if w[u]==w[m])for m in marks)in P3
# Exact finite direct-contact screen. For each tested source word with
# one marked singleton and one marked double, only one within-class edge
# is available to a capacity mechanism restricted to intramark contacts.
fixed={(tuple(sorted(u for u in V if z>>u&1))) for a,b in P
       for z in ([a]if a.bit_count()==2 and b.bit_count()==1 else
                 [b]if b.bit_count()==2 and a.bit_count()==1 else [])}
assert len(fixed)==39
assert all(any(e(u,v)in fixed for z in (a,b)for u,v in combinations(sorted(i for i in V if z>>i&1),2))for a,b in P)
print('19/85 rigid donor; 21/104 595 two-colour states (minimum 3); 22/113 8063 three-colour states (minimum 5)')
print('third mark removes',len(P-ret),'of',len(P),'old states; 39 exact intramark contacts exceed 10-edge budget')

for n,k,total,parts in [(24,3,113,(55,58)),(27,6,131,(67,64))]:
    Y=data(f'bus-{n}')
    J=sphere(Y);assert Y['source']==X and Y['n']==n and len(J)==total
    assert tuple(map(len,Y['pages']))==parts
    names=list(range(21,n));assert len(names)==k
    assert Y['marks']==[19,20]+names
    E0=F|set(combinations(names,2))|{(z,t)for z in (19,20)for t in names}
    assert E0==J and (19,20)not in J
    for h,Q in enumerate(Y['pages']):
        assert set(map(tuple,X['pages'][h]))<set(map(tuple,Q))
        active={(19+h,u)for u in names}
        assert active<=set(map(tuple,Q))
        assert all((20-h,u)not in set(map(tuple,Q))for u in names)
    # The old probes differ; every new name sees both and the other new
    # names. The verified donor rigidity then supplies the palette quota.
    w=Y['word'];proper(w,J,n)
    selected={w[u]for u in Y['marks']}
    assert len(selected)==k+2 and sum(c in selected for c in w[:19])>=2*(k+2)-1
    print(n,total,'pairwise distinct named hues',k+2,'old donor occurrences at least',2*(k+2)-1)
