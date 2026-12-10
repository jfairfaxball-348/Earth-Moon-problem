from itertools import combinations,product
import json, functools, collections, gzip, base64
from pathlib import Path
def e(a,b):return tuple(sorted((a,b)))
def K(A):return set(combinations(sorted(A),2))
V=set(range(10)); holes={(2,3),(4,5)}; F=sorted(K(V)-holes)
A={2,4};W=V-A-{0}
X={e(a,b)for a,b in product(A,W)}&set(F)
assert len(F)==43 and len(X)==12
bits={f:1<<i for i,f in enumerate(F)};full=(1<<len(F))-1
raw=gzip.decompress(base64.b64decode(Path(__file__).with_name('cuts.base64').read_bytes()))
assert len(raw)%6==0
D0=[]
for i in range(0,len(raw),6):
 m=int.from_bytes(raw[i:i+6],'little');assert 0<m<(1<<44)
 j=m>>43
 D0.append((j,[f for f in F if m&bits[f]]))
def kur(F):
    assert len(F)==len(set(F))
    F=set(F)
    while True:
        V={x for f in F for x in f}
        q=next((v for v in V if sum(v in f for f in F)==2),None)
        if q is None:break
        R=[f for f in F if q in f]
        a,b=sorted(set(R[0]+R[1])-{q})
        assert (a,b)not in F
        F=(F-set(R))|{(a,b)}
    V={x for f in F for x in f}
    if len(V)==5 and F==K(V):return
    assert len(V)==6 and len(F)==9
    a=min(V);V1={u if v==a else v for u,v in F if a in (u,v)}
    assert len(V1)==3 and F=={e(u,v)for u,v in product(V1,V-V1)}
cl=set()
for h,L in D0:
    assert h in (0,1)
    q=list(map(tuple,L));kur(q)
    assert set(q)<=set(F)
    m=sum(bits[x]for x in q)
    cl.add((m,0)if h else (0,m))
fixed=sum(bits[f]for f in X)
print('verified',len(cl),'distinct explicit obstructions',flush=True)
calls=0
@functools.lru_cache(None)
def check(Y,N):
    global calls
    calls+=1
    while True:
        if Y&N or Y.bit_count()>24 or N.bit_count()>24:return False
        rest=full&~(Y|N)
        sy=rest if N.bit_count()==24 else 0
        sn=rest if Y.bit_count()==24 else 0
        score=collections.Counter()
        pending=False
        for p,n in cl:
            if p&Y or n&N:continue
            pending=True
            r=(p|n)&rest
            if not r:return False
            if r&(r-1)==0:
                if r&p:sy|=r
                else:sn|=r
            elif not (sy or sn):
                weight=max(1,32>>(r.bit_count()-2))
                while r:
                    x=r&-r;r-=x
                    score[x]+=weight
        if not pending:return True
        if not (sy or sn):break
        Y|=sy;N|=sn
    best=max(score,key=score.get)
    return check(Y|best,N) or check(Y,N|best)
assert check(0,fixed) is False
print('compact common separator impossible, proof tree states:',calls)

def target(clone=None):
    E=K(range(9))-{(2,3),(4,5)}
    Y=0;V=list(range(29+(clone is not None)))
    W={i:i for i in range(9)}; frame=set(range(7))
    for i,(x,y) in enumerate(((2,3),(4,5))):
        B=list(range(9+10*i,19+10*i)); A=B[:5];C=B[5:]
        E|=K(A)|{e(a,c)for a,c in product(A,C)}|{e(C[i],C[(i+1)%5])for i in range(5)}
        E|={e(Y,b)for b in B}|{e((x,y)[j%2],b)for j,b in enumerate(B)}
        spare=sorted(set(range(10))-{Y,x,y});assert len(spare)==7
        W.update(zip(A,[spare[0],x,*spare[1:4]]))
        W.update(zip(C,[spare[k]for k in (4,5,4,5,6)]))
    if clone is not None:
        E|={e(29,i)for i in range(9)if i!=clone};W[29]=clone
    R=list(range(len(V),len(V)+3))
    E|=K(R);W.update(zip(R,(7,8,9)))
    for j,y in enumerate(R):
        E|={e(y,29 if clone==i and j==0 else i)for i in frame}
    assert len(W)==32+(clone is not None) and len(E)==178+8*(clone is not None)
    assert len(set(W.values()))==10 and all(W[a]!=W[b]for a,b in E)
    N={v:{u for u in W if e(u,v)in E}for v in W}
    def clique(k,S):
        while len(S)>=k:
            v=min(S);S=S-{v}
            if k==1 or clique(k-1,S&N[v]):return True
        return False
    assert not clique(9,set(W))
    # In nine colours both X pairs differ: otherwise one whole
    # rank-eight body would exclude its colour and the real anchor
    # hue 0. The nine anchors are distinct. A duplicate has exactly
    # eight anchor neighbours. The receiver triangle sees seven named
    # hues at every vertex and cannot use the other two.
    return len(W),len(E)
print('abstract real-anchor target (no clone; excluded)',target())
print('abstract real-anchor target (mixed clone; open)',target(3))
