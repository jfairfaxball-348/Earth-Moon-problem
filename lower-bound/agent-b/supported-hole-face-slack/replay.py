"""Pure Python replay of the shared-name multi-probe plates."""
import itertools as I
import json
from pathlib import Path

def edge(a,b):
    assert a!=b
    return tuple(sorted((a,b)))

def geom(d):
    n=d['n']; E=list(map(tuple,d['edges']))
    assert len(E)==len(set(E)) and all(0<=u<v<n for u,v in E)
    P=[set(map(tuple,p)) for p in d['pages']]
    assert len(P)==2 and P[0]|P[1]==set(E) and not P[0]&P[1]
    assert len(d['rot'])==2
    for Q,R in zip(P,d['rot']):
        arcs={(u,v) for u,v in Q}|{(v,u) for u,v in Q}
        assert len(R)==n and all(len(x)==len(set(x)) for x in R)
        assert {(u,v) for u,row in enumerate(R) for v in row}==arcs
        left=set(range(n))
        while left:
            u=left.pop(); V=[u]
            for v in V:
                for w in R[v]:
                    if w in left:
                        left.remove(w);V.append(w)
            U={x for x in arcs if x[0] in V}; m=len(U)//2; f=0
            while U:
                s=z=next(iter(U)); f+=1
                while z in U:
                    U.remove(z)
                    a,b=z; z=b,R[b][R[b].index(a)-1]
                assert z==s
            if m:
                assert len(V)-m+f==2
    return set(E)

def K(s):
    return set(I.combinations(sorted(s),2))
def join(s,t):
    return {edge(a,b)for a,b in I.product(s,t)}
def cyc(L):
    return {edge(a,b)for a,b in zip(L,L[1:]+L[:1])}
def verify(d):
    V=d['n'];E=set(map(tuple,d['edges']));Z=d['donor'];Q=d['Q'];R=d['R'];B=d['bank'];H=d['heads'];p,q=H;b,c=B;N=d['name_ports']
    assert len(E)==len(d['edges']) and all(0<=a<b<V for a,b in E)
    assert d['holes0']==[d['hole']]+d['extra_supported'][0] and not d['extra_supported'][1]
    U=d['holes0'];assert set(U)<=set(Z) and len(set(U))==4
    F=K(Q)|join(Q,R)|cyc(R)
    assert len(Q)==3 and len(R)==5 and Q+R==Z
    assert {f for f in E if set(f)<=set(Z)}==F
    C=F|K(B)|K(H)|join(Z,B+H)|{edge(p,b),edge(q,c)}
    C-=join([p],U)
    assert C=={f for f in E if set(f)<=set(Z+B+H)}
    for i,raw in enumerate(d['selector_maps']):
        M={int(a):z for a,z in raw.items()};j=H[i];T=d['open_arms'][i]
        assert set(M)==set(range(12)) and len(set(M.values()))==12 and M[11]==j
        assert sorted(M[a]for a in T)==N[i] and len(T) in (2,4)
        L={(a,b)for a,b in I.combinations(range(12),2)if b>=5 or (a-b)%5 in (1,4)}-{(a,11)for a in T}
        assert {edge(M[a],M[b])for a,b in L}<=E
        assert all(edge(j,t) in E or edge(a,t) in E for a,t in I.product(N[i],B))
    assert join(N[0],U+[c])<=E
    w=d['word10'];assert len(w)==V and set(w)==set(range(10)) and all(w[a]!=w[b]for a,b in E)
    # Rank proof: each head must match a name; coverage excludes the bank.
    # Their real edge makes the two hues different; narrow names support
    # every omitted donor spoke. Donor therefore has at most five hues,
    # contradicting the K3 + C5 requirement.
    P=[set(map(tuple,t))for t in d['core']['pages']]
    assert geom(d['core'])==C
    assert P[0]&{edge(p,b)}=={edge(p,b)}
    assert all(not(set(f)&{p,b})or f==edge(p,b)for f in P[0])
    assert [len(t)for t in P]==[25,30]
    print(V,len(E),d['holes0'],d['core']['n'],[len(t)for t in P])
if __name__=='__main__':
    for d in json.loads(Path(__file__).with_name('graph.json').read_text()):
        verify(d)
