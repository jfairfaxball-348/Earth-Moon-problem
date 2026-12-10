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
Z=json.loads(Path(__file__).with_name('certificate.json').read_text())
S=Z['source'];C=Z['clause'];P=S['base']
def K(V):return set(combinations(sorted(V),2))
def E(D):
    Q=[set(map(tuple,p))for p in D['pages']]
    assert not Q[0]&Q[1]
    return Q
def check(D,rots='rot'):
    A=E(D)
    for P,R in zip(A,D[rots]):rotation(R,P)
    return A
def proper(D,A,w):
    assert len(w)==D['n'] and all(0<=c<9 for c in w)
    assert all(w[u]!=w[v]for u,v in set.union(*A))
def mask(F,w):
    return sum((w[u]==w[v])<<i for i,(u,v) in enumerate(F))
P["n"]=len(P["labels"]);original=check(P);D=set.union(*original);roots=P['roots'];h,*leaf=roots;V=set(range(11))
B=D&K(V)
A=next(q for q in combinations(sorted(V),6)if K(q)|{e(a,b)for a,b in product(q,V-set(q))}<=B)
T=V-set(A);R=B&K(T)
assert len(R)==5 and all(sum(u in f for f in R)==2 for u in T)
assert D-B=={e(u,v)for u,v in product(roots,V)if e(u,v)in D}
assert all(sum(e(u,v)in D for u in roots)==1 for v in V)
for g in S['gates']:
    U=check(g);M={int(k):v for k,v in g['map'].items()};f=g['fold']
    remaining=next(u for u in leaf if u!=f)
    assert set(M)==set(P['labels']) and M[h]==M[f] and len(set(M.values()))==13
    assert U==[{e(M[u],M[v])for u,v in p}for p in original]
    a,b=g['ports'];assert [a,b]==[M[h],M[remaining]] and len(set.union(*U))==61
    assert all((e(a,u)in set.union(*U))!=(e(b,u)in set.union(*U))for u in V)
    assert all(b not in f for f in U[1])
    proper(g,U,g['word'])
    assert g['word'][a]!=g['word'][b]
    # If a and b use the same hue, that hue is excluded from
    # every vertex of a rank-nine K6 joined to a pentagon.
    print('folded inequality',g['n'],list(map(len,U)),g['ports'])

Q=check(C,'rotations');port=C['ports']
assert set.union(*Q)==K(range(10))-{tuple(f)for f in port}
assert all(c not in f for p,c in zip(Q,(1,0))for f in p)
W={int(k):v for k,v in Z['words'].items()}
assert set(W)=={1,2,3}
for k,w in W.items():
    proper(C,Q,w)
    assert mask(port,w)==k<<1 and len({w[i]for i in [0,1,2]})==3

for D in Z['fans']:
    g=S['gates'][D['src']];P=check(D);U=E(g);a,b=g['ports'];root=D['root']
    F=[];M=[]
    used=set(range(13))|{root}
    for m in D['maps']:
        J={int(k):v for k,v in m.items()}
        assert len(set(J.values()))==10 and set(J)==set(range(10))
        assert [J[i]for i in (0,1,2)]==[a,b,root]
        assert used&set(J.values())=={a,b,root}
        used|=set(J.values())
        M.append(J)
        F.extend([[J[u],J[v]]for u,v in port[1:]])
        for h,q in enumerate(Q):
            U[h]|={e(J[u],J[v])for u,v in q}
            assert e((a,b)[h],root)in U[h]
    assert U==P and F==D['flags'] and used==set(range(D['n']))
    r=len(M);assert D['n']==14+7*r and len(set.union(*P))==63+40*r
    for key in product((1,2,3),repeat=r):
        z={i:c for i,c in enumerate(g['word'])};z[root]=min(set(range(9))-{z[a],z[b]})
        for J,k in zip(M,key):
            w=W[k]
            p={w[u]:z[v]for u,v in J.items()if v in z}
            assert len(set(p.values()))==len(p)
            p.update(zip(sorted(set(range(9))-p.keys()),sorted(set(range(9))-set(p.values()))))
            for u,v in J.items():assert z.setdefault(v,p[w[u]])==p[w[u]]
        w=[z[u]for u in range(D['n'])]
        proper(D,P,w);assert mask(F,w)==sum(c<<(2*i)for i,c in enumerate(key))
    print('native shared-output fan',D['n'],list(map(len,P)),3**r,'exact masks')
