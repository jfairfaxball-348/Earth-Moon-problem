"""Standard-library replay of two native spare-return forks."""
from itertools import combinations, product
from pathlib import Path
import json

J=json.loads(Path(__file__).with_name("certificate.json").read_text())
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

T=list(map(tuple,J['ports'])); assert T==[(0,1),(0,2),(3,4),(5,6)]
D=set(range(9)); A=set(range(10)); n=J['n']; assert n==46
MP=[{int(i):v for i,v in m.items()}for m in J['maps']]
src={int(i):v for i,v in J['frame_map'].items()}
p,b=src[J['source_apex']],src[J['source_hole']]
assert (p,b)==(0,16)
baseframe=clique(range(5))|{e(x,y)for x,y in product(range(5),range(5,10))}|{(5,6),(6,7),(7,8),(8,9),(5,9)}
for name,z in zip(J['names'],J['samples']):
    P=list(map(edges,z['pages'])); E=P[0]|P[1]
    assert not P[0]&P[1]
    for r,x in zip(z['rot'],P):
        assert len(r)==n;globe(r,x)
    K=E&clique(A); omitted=set(T)-K
    assert K==clique(A)-omitted and omitted in (set(T),set(T[:3]))
    assert set.union(*map(edges,z['tile']))==K
    U=A.copy();L={int(k):v for k,v in z["ident"].items()}
    assert all(u>=10 and v in A for u,v in L.items())
    for i,M in enumerate(MP):
        m={u:L.get(v,v)for u,v in M.items()}
        assert tuple(m[v]for v in (p,b))==T[i]
        H=set(m.values()); assert H&U==set(T[i])|{v for u,v in L.items()if u in M.values()} and len(H)==20
        U|=H
        assert {e(m[x],m[y])for x,y in baseframe}<=E
        R={m[v]:m[p] if v==b else m[v] for v in src.values()}
        G={e(R[x],R[y])for x,y in E if x in R and y in R}
        V=set(R.values()); assert len(V)==11
        defect=clique(V)-G
        assert G<=clique(V)
        ends=[e(m[src[x]],m[src[y]])for x,y in [(7,10),(9,11)]]
        assert defect==set(ends)|{e(m[src[7]],m[src[9]])}
        assert set(J['support'])=={src[7],src[10]}
        S={m[x]for x in J['support']}
        frame={m[u]for u in range(10)}
        assert all(any(e(v,x)in E or (x==m[p] and e(v,m[b])in E) for v in S)for x in frame)
        # In the contracted local K11-minus-complement-P4 every 9-word
        # must use both ends of the P4 as classes; the supports agree.
        # The K5 joined to an odd C5 requires eight hues, all seen by
        # those equal supports jointly, so their common hue is its spare.
        allowed={u for u in range(1,10) if u!=i+1
                 and not any(e(v,u) in E for v in S)}
        if S&A:allowed&=S&A
        assert set(map(int,z['returns'][str(1<<i)]))==allowed
        for u,w in z['returns'][str(1<<i)].items():
            assert len(w)==n and set(w)<=D and all(w[a]!=w[b] for a,b in E)
            assert sum((w[a]==w[b])<<i for i,(a,b)in enumerate(T))==1<<i
            assert {w[v]for v in S}=={w[int(u)]} and w[int(u)] not in {w[x]for x in frame}
    assert U==set(range(n))-set(L) and all(u in U and v in U for u,v in E)
    allowed={m for m in range(1,16) if m&3!=3 and all(not (m>>i&1) for i,t in enumerate(T)if t in K)}
    assert set(map(int,z['modes']))==allowed
    for m,w in z['modes'].items():
        assert len(w)==n and set(w)<=D and all(w[a]!=w[b] for a,b in E)
        assert sum((w[a]==w[b])<<i for i,(a,b)in enumerate(T))==int(m)
    print(name,len(U),len(E),list(map(len,P)),len(allowed),[sorted(map(int,z['returns'][str(1<<i)]))for i in range(2)])

# In the last drawing the actual 24--44 edge couples the other support
# of each lane. If both triggers differ, one and only one lane is active.
# Left: 7=24, which excludes 44 by 24--44 (42 was already excluded).
# Right: 42=44, and 7--42 excludes that common hue.
z=J['samples'][-1]
E=set.union(*map(edges,z['pages']))
assert z['ident']=={'26':7} and {e(24,44),e(7,42)}<=E
assert [{m[u]for u in J['support']} for m in MP]==[{24,26},{42,44}]
assert all(w[7]!=w[44] for k in ['1','2'] for w in z['returns'][k].values())
