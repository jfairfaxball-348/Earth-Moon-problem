#!/usr/bin/env python3
"""Independently replay a pure-passive four-face icosahedral assembly."""
import json,sys
from pathlib import Path
from itertools import combinations
from functools import lru_cache
from rotation import edge,edges,sheet
P=Path(__file__).resolve().parent
def K(U):return set(combinations(sorted(U),2))
def geom(d):
    n=d['n'];E=edges(d['edges'],n);Q=[edges(q,n)for q in d['pages']]
    assert len(Q)==len(d['rot'])==2 and not Q[0]&Q[1] and Q[0]|Q[1]==E
    for a,r in zip(Q,d['rot']):sheet(n,a,r)
    return E,Q
def allfaces(R):
    to={(u,v):(v,R[v][(R[v].index(u)-1)%len(R[v])])for v in range(len(R)) for u in R[v]}
    seen=set()
    for d in to:
        if d in seen:continue
        z=d;v=[]
        while z not in seen:seen.add(z);v.append(z[0]);z=to[z]
        assert z==d
        yield v
def colourable(V,E,k):
    m=len(V);M={v:i for i,v in enumerate(V)};U=[0]*m
    for u,v in E:
        if u in M and v in M:
            a,b=M[u],M[v];U[a]|=1<<b;U[b]|=1<<a
    full=(1<<m)-1; A=[[]for _ in range(m)]
    def enumerate_indep(S,T):
        while T:
            e=T&-T;T^=e;i=e.bit_length()-1;W=S|e
            for j in range(m):
                if W>>j&1:A[j].append(W)
            enumerate_indep(W,T&~U[i])
    enumerate_indep(0,full)
    for a in A:a.sort(key=int.bit_count,reverse=True)
    cap=max(x.bit_count()for q in A for x in q)
    @lru_cache(None)
    def f(S,c):
        n=S.bit_count()
        if not n:return True
        if n>cap*c:return False
        if c>=n:return True
        u=max((i for i in range(m)if S>>i&1),key=lambda i:(S&U[i]).bit_count())
        return any(f(S^W,c-1) for W in A[u]if W&S==W and n-W.bit_count()<=cap*(c-1))
    return f(full,k)
def assembly(d):
    E,G=geom(d);T=d['local'];A,Q=geom(T);R=set(T['base']);h=T['hub'];r=d['body_rank']
    body=sorted(set(range(T['n']))-{h})
    assert len(R)==3 and R<=set(body) and all(h not in e for e in Q[1])
    assert {u for u in body if edge(u,h)not in A}==R
    assert K(R)<=Q[1]
    assert any(len(f)==3 and set(f)==R for f in allfaces(T['rot'][1]))
    if T.get('triples')==0:
        assert all(A&K(B) for B in combinations(body,3))
        assert len(body)>2*(r-1)
    assert not colourable(body,A,r-1)
    B={tuple(e)for e in d['base_edges']};F=d['faces'];n0=12
    assert len(B)==30 and sorted(sum(F,[]))==list(range(12)) and len(F)==4
    br=d['base_rot'];sheet(n0,B,br);faces={frozenset(u) for u in allfaces(br)if len(u)==3}
    assert all(frozenset(f)in faces for f in F)
    assert all(B&K(V)for V in combinations(range(12),4))
    P0=[set(B),set()];g=d['hub'];used=set(range(12))|{g};assert g>=12
    for f,o in zip(F,d['mounts']):
        M=dict(o);assert set(M)==set(range(T['n'])) and len(set(M.values()))==T['n']
        assert M[h]==g and {M[x]for x in R}==set(f)
        assert set(M.values())&used==set(f)|{g}
        used.update(M.values())
        for j in range(2):P0[j]|={edge(M[u],M[v])for u,v in Q[1-j]}
    assert used==set(range(d['n'])) and P0==G
    w=d['word'+str(r+1)];assert len(w)==d['n'] and set(w)==set(range(r+1))
    assert all(w[u]!=w[v]for u,v in E)
    # An r-colouring uses the pole hue in each rank-r body. The only
    # possible locations lie in four disjoint faces, but alpha(B)<=3.
    print('Native exact',r+1,'on',d['n'],len(E),'with full spherical sheets')
if __name__=='__main__':
    for f in ([Path(sys.argv[1])] if len(sys.argv)>1 else [P/'control.json',P/'odd-control.json']):
        assembly(json.loads(f.read_text()))
