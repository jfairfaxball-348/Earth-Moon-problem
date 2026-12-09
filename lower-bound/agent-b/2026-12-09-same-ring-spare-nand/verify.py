"""Independently replay the pivot guards and exact ring singleton projection."""
import itertools as I
from collections import Counter
import json
from pathlib import Path

J=json.loads(Path(__file__).with_name('certificate.json').read_text())
def edge(u,v):return tuple(sorted((u,v)))
def clique(V):return {edge(u,v)for u,v in I.combinations(V,2)}
def pages(q):
    P=[set(map(tuple,p))for p in q['pages']]
    assert not P[0]&P[1]
    assert all(a<b for p in P for a,b in p)
    return P
def valid(w,E,k):
    return all(0<=w[u]<k and 0<=w[v]<k and w[u]!=w[v]for u,v in E)
def sphere(R,E):
    T={(u,v)for u,row in enumerate(R)for v in row}
    assert len(T)==sum(map(len,R)) and all(u!=v and (v,u)in T for u,v in T)
    assert {edge(u,v)for u,v in T}==E
    U=set(range(len(R)))
    while U:
        u=min(U);S={u};W=[u]
        for u in W:
            for v in R[u]:
                if v not in S:S.add(v);W.append(v)
        U-=S
        D0={(u,v)for u,v in T if u in S}
        m=len(D0)//2;f=int(not D0)
        while D0:
            t=a,b=min(D0)
            while (a,b)in D0:
                D0.remove((a,b));a,b=b,R[b][(R[b].index(a)+1)%len(R[b])]
            assert (a,b)==t;f+=1
        assert len(S)-m+f==2

N=J['gate'];Q=pages(N);O=Q[0]|Q[1]
assert N['ports']==[[0,15],[3,16]]
H={edge(0 if a==15 else 3 if a==16 else a,0 if b==15 else 3 if b==16 else b)for a,b in O}
K=range(4);X=range(4,15)
assert H==clique(K)|(clique(range(4,10))-{(4,5)})|(clique([4,*range(10,15)])-{(4,10)})|{(5,10)}|{(a,b)for a,b in I.product(K,X)}
# A 5-colouring of the Hajós body would give the common colour of site 4
# to both tips 5 and 10, contrary to their actual edge. Four further
# colours for the joined K4 are mandatory. Thus both gate flags true is impossible.
assert set(N['words'])=={'0','1','2'}
for k,w in N['words'].items():
    assert valid(w,O,9) and (w[0]==w[15])+2*(w[3]==w[16])==int(k)
for g,j in zip(Q,(15,0)):assert not any(j in e for e in g)
for p,r in zip(Q,N['rot']):sphere(r,p)

alias={int(v):int(u)for v,u in J['alias'].items()}
for chart in J['charts']:
    B=chart['base'];Z=pages(B);C=chart['whole'];P=pages(C);E=P[0]|P[1]
    z=B['ring'];assert z==[0,2,1,3,4];B6=set(range(5,11))
    starts={int(i):v for i,v in B['probes'].items()}
    I0=sorted(starts);L={int(i):set(v) for i,v in B['profiles'].items()}
    A={i:sorted(B6-L[i]) for i in I0};added=set(map(tuple,B['added']))
    assert all(len(L[i])==4 and len(A[i])==2 and L[i]<=B6 for i in I0)
    bad=list(map(tuple,B['guards']))
    cycle={(i,j):edge(z[i],z[j])for i,j in [(i,(i+1)%5) for i in range(5)]}
    S={i:set(cycle[j,(j+1)%5])for i in I0 for j in [alias.get(i,i)]}
    expect=clique(B6)|set(cycle.values())|{(u,v)for u,v in I.product(range(5),B6)}
    expect|={edge(u,x)for i,x in starts.items()for u in S[i]|L[i]}
    expect|={edge(starts[i],a)for i,a in added}
    expect|={edge(starts[i],starts[j])for i,j in bad}
    assert expect==Z[0]|Z[1]
    for p,r in zip(Z,B['rot']):sphere(r,p)
    # The exact lists at the probes are the two remaining clique hues and the
    # remaining ring hue at the chosen edge. Mount one NAND2 on each equality
    # against the two clique hues. Its other flag, if true, vetoes that hue.
    maps=[{int(a):b for a,b in m.items()} for m in C['maps']]
    keys=[(i,a)for i in I0 for a in A[i] if (i,a)not in added]
    assert list(map(tuple,C['keys']))==keys and len(maps)==len(keys)
    V=set(range(B['n']));P0=[p.copy()for p in Z]
    for (i,a),m,out in zip(keys,maps,C['flags']):
        assert m[0]==a and m[15]==starts[i] and set(m.values())&V=={a,starts[i]}
        assert out==[m[3],m[16]] and len(set(m.values()))==17
        V.update(m.values())
        for j,z0 in enumerate(Q):P0[j]|={edge(m[a],m[b])for a,b in z0}
    assert V==set(range(C['n'])) and P0==P
    assert C['n']==B['n']+15*len(keys) and sum(map(len,P))==len(expect)+79*len(keys)
    for p,r in zip(P,C['rot']):sphere(r,p)
    modes=set()
    for w0 in I.product(range(3),repeat=5):
        if any(w0[i]==w0[(i+1)%5]for i in range(5)):continue
        # Normalize unique three-colour C5 by the position of the singleton,
        # with a deterministic order for the other two hues.
        s=next(i for i,c in enumerate(w0) if w0.count(c)==1)
        if w0[s]!=2 or w0[(s+1)%5]!=0:continue
        root=dict(zip(range(5,11),range(6)))
        root.update({u:6+c for u,c in zip(z,w0)})
        assert valid(root,{p for p in expect if max(p)<11},9)
        spare={i:(set(range(6,9))-{root[u]for u in S[i]}).pop()for i in I0}
        for mask in range(1<<len(maps)):
            veto=added|{k for j,k in enumerate(keys)if mask>>j&1}
            LL=[[spare[i],*[root[a]for a in A[i]if (i,a)not in veto]]for i in I0]
            for W in I.product(*LL):
                X=dict(zip(I0,W))
                if any(X[i]==X[j]for i,j in bad):continue
                w=root|{u:X[i]for i,u in starts.items()}
                assert valid(w,expect,9)
                for t,m in enumerate(maps):
                    quiet=w[m[0]]==w[m[15]]
                    u=N['words'][str(quiet+2*(mask>>t&1))]
                    p={u[0]:w[m[0]],u[15]:w[m[15]]}
                    assert len(set(p.values()))==len(p)
                    p.update(zip(sorted(set(range(9))-set(p)),sorted(set(range(9))-set(p.values()))))
                    for j,v in m.items():w[v]=p[u[j]]
                assert valid(w,E,9)
                modes.add((z[s],mask))
                break
    full=(1<<len(maps))-1
    full=(1<<len(maps))-1
    assert not any(mask==full for _,mask in modes)
    if len(maps)==3:assert {m for s,m in modes}==set(range(full))
    unreachable=set(range(full+1))-{m for s,m in modes}
    print('minimum forbidden activation size',min(m.bit_count() for m in unreachable))
    print('NATIVE EXACT NINE: NAND',len(maps),C['n'],len(E),'layers',list(map(len,P)),'mode count',len(modes))
