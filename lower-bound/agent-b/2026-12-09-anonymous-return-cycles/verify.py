"""Replay exact anonymous-hue supports on two real interaction triangles."""
from itertools import combinations,product
from pathlib import Path
import base64,json,zlib

def e(a,b):return tuple(sorted((a,b)))
def clique(V):return set(combinations(sorted(V),2))
def edges(v):return set(map(tuple,v))
def globe(rot,E):
    n=len(rot)
    D={(u,v)for u,row in enumerate(rot)for v in row}
    assert len(D)==sum(map(len,rot))
    assert all(0<=v<n and u!=v and (v,u) in D for u,v in D)
    assert {e(u,v)for u,v in D}==E
    unused=set(range(n))
    while unused:
        s=min(unused);Q=[s];V={s}
        for u in Q:
            for v in rot[u]:
                if v not in V:V.add(v);Q.append(v)
        unused-=V
        A={(u,v)for u in V for v in rot[u]}
        m=len(A)//2;f=int(not A)
        while A:
            d=u,v=min(A)
            while (u,v)in A:
                A.remove((u,v))
                u,v=v,rot[v][(rot[v].index(u)+1)%len(rot[v])]
            assert (u,v)==d
            f+=1
        assert len(V)-m+f==2

root=Path(__file__).parent
Z=json.loads(root.joinpath('certificate.json').read_text())
R=json.loads(root.joinpath('retained.json').read_text())
N=78; V=range(N)
P=list(map(edges,Z['pages']));Q=list(map(edges,R['pages']))
assert len(P[0])==218 and len(P[1])==219
assert len(Q[0])==225 and len(Q[1])==224
M=Z['maps']; assert M==R['maps']==[list(range(8+10*i,18+10*i))for i in range(7)]
F=P[0]|P[1];G=Q[0]|Q[1]
for RR,PP in [(Z['rot'],P),(R['rot'],Q)]:
    assert not PP[0]&PP[1]
    for rr,p in zip(RR,PP):
        assert len(rr)==N; globe(rr,p)
assert R['word'][:8]==list(range(8))
assert all(R['word'][u]!=R['word'][v] and 0<=R['word'][u]<9 and 0<=R['word'][v]<9 for u,v in G)
core=clique(range(8))
for i,lobe in enumerate(M):
    S=set(lobe)
    core|=clique(lobe[:5])|{e(u,v)for u,v in product(lobe[:5],lobe[5:])}
    core|={e(lobe[5+j],lobe[5+(j+1)%5])for j in range(5)}
    core|={e(i+1,u)for u in S}
assert len(core)==378
A=set.union(*map(edges,Z['source_pages']))
assert core<=A and len(A)==443
# Head-to-private contacts still belong to the 414-edge scaffold.
# All other pre-existing contacts we remove here are the listed comparators.
D={tuple(f)for h,f in Z['comparators']}
assert D<=A-core and all(u==0 and v>=8 for u,v in A-core-D)
RANK={u:i for i,W in enumerate(M)for u in W}
assert Q[0]|Q[1]==A|edges(R['added']) and A&edges(R['added'])==set()
assert F==(A-D)|edges(Z['added']) and (A-D)&edges(Z['added'])==set()
for I,N0 in [(Z,23),(R,6)]:
    assert len(I['added'])==N0
    assert all(u in RANK and v in RANK and RANK[u]!=RANK[v]for u,v in I['added'])
coupled={e(RANK[u],RANK[v])for u,v in Z['added']};assert len(coupled)==10

# K5 join odd C5 uses at least eight hues, none the cone apex's.
# In ordinary nine-colouring of the graph, every lobe must therefore
# contain the unique anonymous hue (8) left by the normalized trunk.
# Its exact support is a nonempty stable set in the lobe.
def domain(S):
    return [{u}for u in S]+[{u,v}for u,v in combinations(S,2)if e(u,v)not in F]
W=zlib.decompress(base64.b64decode(''.join(root.joinpath('replay-'+str(i)).read_text()for i in range(4))))
at=0
for tri,infeasible,feasible in [((1,4,6),282,3093),((2,3,4),576,2799)]:
    assert clique(tri)<=coupled
    L=set.union(*(set(M[j])for j in tri));ct=0;bad=0
    for j,T in enumerate(product(*(domain(M[k])for k in tri))):
        S=set.union(*T)
        if F&clique(S):
            bad+=1
            continue
        assert (W[at]<<8)|W[at+1]==j
        w=W[at+2:at+2+N];at+=2+N
        assert len(w)==N and tuple(w[:8])==tuple(range(8)) and all(c<9 for c in w)
        assert all(w[u]!=w[v]for u,v in F)
        assert {u for u in L if w[u]==8}==S
        ct+=1
    assert (bad,ct)==(infeasible,feasible)
    print('interaction triangle',tri,'exact support triples',ct,'excluded by actual edges',bad)
assert at==len(W)
