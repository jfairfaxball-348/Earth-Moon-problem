from pathlib import Path
from itertools import combinations,product
import json
from rotation_replay import verify_pages,edge

R=Path(__file__).parent
a=json.loads((R/'certificate.json').read_text());T=a['chart']
P=verify_pages(T);F=P[0]|P[1]
seed=T['seed'];tile=T['tile'];S=verify_pages(seed);B=verify_pages(tile)
M={int(k):v for k,v in T['map'].items()}
assert P==[S[i]|{edge(M[u],M[v])for u,v in B[i]}for i in (0,1)]
K=lambda X:set(combinations(sorted(X),2))
J=lambda X,Y:{edge(x,y)for x,y in product(X,Y)}
C=lambda W:{edge(x,y)for x,y in zip(W,W[1:]+W[:1])}
xy,rs,ph=(0,1),(3,4),(2,5)
assert B[0]|B[1]==K(range(10))-{xy,rs,ph}
x,y=seed['split'];p=T['p'];h=T['hole'];r,s=T['bridge']
assert [M[u]for u in (0,1,2,3,4,5)]==[x,y,p,r,s,h]
inner=sorted(set(range(13))-{x,y,p});old_hubs=set(range(6))-{x}
rim=list(range(6,11))
G=K(old_hubs)|J(old_hubs,rim)|C(rim)
I=[set(map(tuple,Q))for Q in seed['original_split_pages']]
assert I[0]|I[1]==(S[0]|S[1])-J({p},range(12))
assert (I[0]|I[1])&K(inner)==G
assert all(sum(edge(z,u)in I[0]|I[1]for z in (x,y))==1 for u in inner)
assert not I[0]&I[1] and all(x in e or y not in e for e in I[0]) and all(y in e or x not in e for e in I[1])
assert len(P[0])==50 and len(P[1])==52 and F&K({p,h,r,s})==J({p,h},{r,s})
m=a['word_modes'];assert set(m)=={'01','10','11'}
for k,w in m.items():
    assert len(w)==20 and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in F)
    assert k==str(int(w[p]==w[h]))+str(int(w[r]==w[s]))
R=a['deletion_escapes'];assert len(R)==len(F) and {tuple(e)for e,w in R}==F
for e,w in R:
    assert len(w)==20 and set(w)<=set('012345678') and all(w[u]!=w[v]for u,v in F-{tuple(e)})
    assert w[p]!=w[h] and w[r]!=w[s]
def parts(n,m=1):
    if n==0:yield []
    for x in range(m,n+1):
        for L in parts(n-x,x):yield [x]+L
def spec(L):
    opts=[range(s-1,3*s-5)if s>=3 else [s-1]for s in L]
    for A in product(*opts):
        c=sum(A)
        d=sum(min(s,3*s-3-e)if s>=3 else s for s,e in zip(L,A))
        yield c,d
T={m:(0,set())for m in range(23,28)}
for L in parts(12):
    if len(L)<2:continue
    for c,d in spec(L):
        if c not in T:continue
        z,B=T[c]
        if d>z:T[c]=(d,{tuple(L)})
        elif z==d:B.add(tuple(L))
assert T=={m:(31-m,{(1,11)})for m in range(23,28)}
print('20/102 native equality-OR; all 3 allowed modes and every edge-deletion escape replay')
