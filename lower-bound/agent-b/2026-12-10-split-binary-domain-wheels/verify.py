"""Standard-library replay for physical guard-edge palette relays."""
import json
from pathlib import Path

def e(a,b):
    return tuple(sorted((a,b)))

def rotation(R,E):
    D={(u,v) for u,row in enumerate(R) for v in row}
    assert len(D)==sum(map(len,R))
    assert all(0<=v<len(R) and u!=v and (v,u) in D for u,v in D)
    assert {e(u,v) for u,v in D}==E
    left=set(range(len(R)))
    while left:
        u=min(left);Q=[u];V={u}
        for u in Q:
            for v in R[u]:
                if v not in V:
                    V.add(v);Q.append(v)
        left-=V;arcs={(u,v) for u in V for v in R[u]}
        m=len(arcs)//2;f=int(not arcs)
        while arcs:
            initial=u,v=min(arcs)
            while (u,v) in arcs:
                arcs.remove((u,v))
                u,v=v,R[v][(R[v].index(u)+1)%len(R[v])]
            assert (u,v)==initial
            f+=1
        assert len(V)-m+f==2

from itertools import combinations
Z=json.loads(Path(__file__).with_name('certificate.json').read_text())
def E(P):return set(map(tuple,P))
def K(V):return set(combinations(sorted(V),2))
def d(X):return {int(k):v for k,v in X.items()}
def cert(D):
    P=list(map(E,D['pages']))
    assert not P[0]&P[1]
    for R,Q in zip(D['rot'],P):
        assert len(R)==D['n']
        rotation(R,Q)
    return P
def proper(D,P,W):
    assert len(W)==D['n'] and all(0<=v<9 for v in W)
    assert all(W[u]!=W[v]for u,v in set.union(*P))
def bit(W,F):return sum((W[u]==W[v])<<i for i,(u,v) in enumerate(F))
def quiet(P,F):return [i for i,S in enumerate(F)if all(len(set(S)&{u for f in q for u in f})==1 for q in P)]
A=Z['tile'];P=cert(A);M=d(A['fold']);O=list(map(E,A['source']))
a,b,t=1,10,9
u,s,w=M[t],M[a],M[b]
port=A['ports'];assert port==[[t,s],[t,w],[t,u],[a,s],[b,w]]
assert P==[O[0],{e(M.get(x,x),M.get(y,y))for x,y in O[1]}]
assert (s,w)in P[1]
assert quiet(P,port)==list(range(5))
assert not (O[0]&O[1])
G=K(range(12))-(O[0]|O[1]|{e(t,a),e(t,b)})
V={v for f in G for v in f};assert len(G)==len(V)==5 and all(sum(v in f for f in G)==2 for v in V)
# The source, with both signal inequalities adjoined, is K7 joined
# to a C5 (the complement of a C5 on five sites). It needs 10 colours.
# Reading all three aliases as equal recovers that source inequality
# graph when x,y both differ; the actual guard edge rules out x=y=1.
W={int(k):v for k,v in A['words'].items()}
assert set(W)=={k for k in range(32)if k&3!=3 and k!=28}
for k,v in W.items():
    proper(A,P,v)
    assert bit(v,port)==k

def exact(D,G,P,target):
    r=D['r'];M=list(map(d,D['maps']));q=[target>>(3*j)&7 for j in range(r)]
    # If all aliases agree, an odd rim can't alternate.
    if r%2 and all(i==7 for i in q):return
    # Otherwise allow a single broken edge, with both ends cold.
    # All other rim edges can alternate as before.
    if r%2:
        j=next(j for j in range(r)if q[j]!=7)
        x={ (j+1+i)%r:i%2 for i in range(r)}
    else:x={i:i%2 for i in range(r)}
    out={r:8}
    for i in range(r):
        h=i%2 if r%2==0 or i!=r-1 else 2
        out[i]=8 if x[i] else h
    for i,J in enumerate(M):
        y=W[x[i]|x[(i+1)%r]<<1|q[i]<<2]
        pr={y[u]:out[v]for u,v in J.items()if v in out}
        assert len(pr)==len(set(pr.values()))
        pr.update(zip(sorted(set(range(9))-pr.keys()),sorted(set(range(9))-set(pr.values()))))
        for u,v in J.items():assert out.setdefault(v,pr[y[u]])==pr[y[u]]
    return [out[u]for u in range(D['n'])]

for D in Z['wheels']:
    r=D['r'];B=cert(D);A0=[set(),set()];T=[]
    for j,J in enumerate(map(d,D['maps'])):
        assert [J[x]for x in (t,s,w)]==[r,j,(j+1)%r]
        for h in (0,1):A0[h]|={e(J[x],J[y])for x,y in P[h]}
        T.extend([[J[x],J[y]]for x,y in port[2:]])
    assert T==D['ports'] and A0==B
    assert quiet(B,T)==list(range(3*r))
    misses=[]
    for a0 in range(1<<(3*r)):
        W0=exact(D,T,B,a0)
        if W0 is None:misses.append(a0);continue
        proper(D,B,W0);assert bit(W0,T)==a0
    assert misses==D['blocked']
    print('split wheel',r,D['n'],list(map(len,B)),len(misses),'blocked alias masks')

for D in Z['folds']:
    B=cert(D)
    C=next(c for c in Z['wheels']if c['r']==D['parent']);A0=cert(C)
    M=d(D['map'])
    assert set(M)==set(range(C['n'])) and set(M.values())==set(range(D['n']))
    assert B==[{e(M[u],M[v])for u,v in p}for p in A0]
    assert all(M[u]==M[v]for j,(u,v)in enumerate(C['ports'])if j in D['fold'])
    assert D['ports']==[[M[u],M[v]]for j,(u,v)in enumerate(C['ports'])if j not in D['fold']]
    assert quiet(B,D['ports'])==D['quiet']
    # Check the folded subspace of the parent: physical folds equal
    # setting the folded comparisons hot in its exact projection.
    r=D['r'];f=set(D['fold']);G0=D['ports']
    inv=set(D['map'].values())
    assert r%2 and inv==set(range(D['n']))
    for m in range((1<<len(G0))-1):
        z=0;i=0
        for k in range(3*r):
            if k in f:z|=1<<k
            else:z|=((m>>i)&1)<<k;i+=1
        y=exact(C,C['ports'],A0,z);assert y
        w={}
        for u,v in M.items():assert w.setdefault(v,y[u])==y[u]
        W0=[w[v]for v in range(D['n'])]
        proper(D,B,W0);assert bit(W0,G0)==m
    print('part-folded',r,D['n'],list(map(len,B)),len(G0),len(D['quiet']),'quiet aliases')
