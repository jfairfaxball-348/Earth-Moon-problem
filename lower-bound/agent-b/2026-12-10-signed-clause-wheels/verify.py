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

from itertools import combinations,product
import base64,gzip
Z=json.loads(gzip.decompress(base64.b64decode(Path(__file__).with_name('certificate.base64').read_bytes())))
def pairs(D):
    return [set(map(tuple,q))for q in D['pages']]
def edges(Q):
    assert not Q[0]&Q[1]
    return Q[0]|Q[1]
def K(D):
    return set(combinations(sorted(D),2))
def internal(D,w):
    assert len(w)==D['n'] and all(0<=c<9 for c in w)
    assert all(w[u]!=w[v]for u,v in edges(pairs(D)))
def mask(w,T):
    return sum((w[a]==w[b])<<i for i,(a,b) in enumerate(T))
def face(R,a,b):
    first=(a,b);F=[]
    while not F or (a,b)!=first:
        F.append(a);a,b=b,R[b][(R[b].index(a)+1)%len(R[b])]
    return F

A,C=Z['sourceA'],Z['sourceC'];PA,PC=pairs(A),pairs(C)
EA,EC=edges(PA),edges(PC);N=set(range(A['n']));AG=A['flags']
for D,Q,r in [(A,PA,'rot'),(C,PC,'rotations')]:
    for E,R in zip(Q,D[r]):rotation(R,E)
H=N-set(sum(AG,[]));B=set(map(tuple,A['body']))
assert B==EA&K(H) and len(H)==10
Q=next(Q for Q in combinations(H,5)if K(Q)|{e(x,y)for x,y in product(Q,H-set(Q))}<=B)
R=H-set(Q);Rim=B&K(R)
assert all(sum(v in f for f in Rim)==2 for v in R)
assert all(any(e(v,u)in EA for u in f)for v in H for f in AG)
assert any(e(a,b)in EA for a,b in product(*AG))
assert EC==K(range(10))-{tuple(t)for t in C['ports']}
# A: if both flags agree, two distinct hues are excluded from the
# rank-eight K5 joined to a pentagon. C: at least one of three agrees.

F=Z['tiles']
for z,T in enumerate(F):
    P=pairs(T);ET=edges(P);ports=T['ports'];S=[set(q)for q in PC]
    assert z==T['sign'] and len(T['adapter_maps'])==z.bit_count()
    used=set(range(10));want=[list(x)for x in C['ports']]
    for j,mp in T['adapter_maps']:
        M={int(u):v for u,v in mp.items()}
        assert set(M)==N and len(set(M.values()))==len(N)
        assert z>>j&1 and [M[u]for u in AG[1-j]]==want[j]
        assert set(M.values())&used==set(want[j])
        want[j]=[M[u]for u in AG[j]];used|=set(M.values())
        for h in (0,1):S[h]|={e(M[u],M[v])for u,v in PA[h]}
    assert ports==want and S==P and used==set(range(T['n']))
    assert set(map(int,T['words']))==set(range(8))-{z}
    for k,w in T['words'].items():
        k=int(k);internal(T,w);assert mask(w,ports)==k
        a,b=ports[0];c,d=ports[1];u,v=ports[2]
        assert [w[a],w[b],w[c],w[d],w[u]]==[0,int(not(k&1)),2,2+int(not(k&2)),8]
    hub=ports[2][0]
    for h in (0,1):
        a,b=ports[0][h],ports[1][h]
        assert T['sector'][h]==[a,b,hub]
        R=T['shadows'][h];rotation(R,P[h]|K([a,b,hub]))
        assert any(len(f)==3 and set(f)=={a,b,hub}for f in [face(R,a,b),face(R,b,a)])
        assert all(ports[0][1-h] not in f for f in P[h])
        # Shared actual hub-rim edges, if present, agree in ownership
        # with the corresponding shadow. Shared signal-pair edges absent.
        assert all(e(ports[j][1-h],hub)not in P[h] and tuple(ports[j])not in P[h] for j in (0,1))
    print('sector',z,T['n'],list(map(len,P)),len(T['words']),'exact modes')

for D in Z['wheels']:
    P=pairs(D);E=edges(P);internal(D,D['word'])
    for R,Q in zip(D['rot'],P):rotation(R,Q)
    sign=D['sign'];r=len(sign);hub=D['hub'];Y=D['leaves'];M=[{int(u):v for u,v in q.items()}for q in D['maps']]
    U=[set(),set()];assert hub==2*r
    for i,z in enumerate(sign):
        T=F[z];q=M[i];j=(i+1)%r
        a,b,c=T['ports']
        assert [q[u]for u in a+b+c]==[2*i,2*i+1,2*j,2*j+1,hub,Y[i]]
        for h in (0,1):U[h]|={e(q[u],q[v])for u,v in T['pages'][h]}
    assert U==P
    count=0
    for k in range(1<<(2*r)):
        x=[k>>i&1 for i in range(r)];y=[k>>(r+i)&1 for i in range(r)]
        if not all((x[i]^(z&1)) or (x[(i+1)%r]^(z>>1)) or y[i] for i,z in enumerate(sign)):continue
        count+=1;rim=[i%2 for i in range(r)]
        if r%2:rim[-1]=2
        W={hub:8}
        for i,t in enumerate(rim):W.update({2*i:2*t,2*i+1:2*t+int(not x[i])})
        for i,z in enumerate(sign):
            t=x[i]|(x[(i+1)%r]<<1)|(y[i]<<2)
            w=F[z]['words'][str(t)];q=M[i]
            perm={w[u]:W[v]for u,v in q.items()if v in W}
            assert len(perm)==len(set(perm.values()))
            perm.update(zip(sorted(set(range(9))-perm.keys()),sorted(set(range(9))-set(perm.values()))))
            for u,v in q.items():assert W.setdefault(v,perm[w[u]])==perm[w[u]]
        internal(D,[W[u]for u in range(D['n'])])
        assert all((W[hub]==W[v])==bool(c)for v,c in zip(Y,y))
    assert count==D['count']
    print('wheel',sign,D['n'],list(map(len,P)),count,'exact modes')
