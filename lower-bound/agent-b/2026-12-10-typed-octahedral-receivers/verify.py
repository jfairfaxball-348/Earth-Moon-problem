#!/usr/bin/env python3
"""Replay ordinary colour modes and orientable rotation systems; standard library only."""
import itertools as it
import json
from pathlib import Path

def edge(a,b):
    assert a != b
    return tuple(sorted((a,b)))

def verify_pages(record):
    n=record['n']
    pages=[]
    for raw,rot in zip(record['pages'],record['rot'],strict=True):
        assert len(rot)==n
        Q={edge(*f) for f in raw}
        assert len(Q)==len(raw) and all(0<=a<b<n for a,b in Q)
        assert all(len(set(N))==len(N) and set(N)=={b if a==u else a for a,b in Q if u in (a,b)}
                   for u,N in enumerate(rot))
        left=set(range(n))
        while left:
            start=min(left)
            grow=[start]
            C={start}
            for u in grow:
                for w in rot[u]:
                    if w not in C:
                        C.add(w);grow.append(w)
            left-=C
            if len(C)==1:continue
            D={(u,v) for u in C for v in rot[u]}
            todo=D.copy();f=0
            while todo:
                a,b=first=min(todo)
                f+=1
                while (a,b) in todo:
                    todo.remove((a,b));a,b=b,rot[b][(rot[b].index(a)-1)%len(rot[b])]
                assert (a,b)==first
            assert len(C)-len(D)//2+f==2
        pages.append(Q)
    assert len(pages)==2 and not pages[0]&pages[1]
    return pages[0]|pages[1]

def es(L):
    return {edge(*f)for f in L}
def p2(W):
    return set(it.combinations(sorted(W),2))
def body():
    return (p2(range(8))-{(0,2)})|(p2([0,*range(8,15)])-{(0,9)})|{(2,9)}
def inspect_macro(r):
    E=verify_pages(r['native']);a=r['native'];H=a['typed_holes'];roots=[15,16]
    Q=body()|{tuple(roots)}|{(u,v)for v,Z in zip(roots,H)for u in range(15)if u not in Z}
    assert a['n']==17 and len(E)==82 and E==Q
    word=a['word8'];assert set(word)==set(range(8)) and all(word[u]!=word[v]for u,v in E)
    witness=set()
    for b,w in r['accepted']:
        assert set(w)<=set(range(9)) and w[15]==0 and w[16]==1 and all(w[u]!=w[v]for u,v in E)
        assert b==[int(w[u]==c)for c,U in enumerate(H)for u in U]
        witness.add(tuple(b))
    assert witness==set(it.product((0,1),repeat=4))-{(0,0,0,0)}
    print('native 17/82, exactly eight, fifteen typed patterns in ordinary nine')
def clique(E,n):
    A=[{w for w in range(n)if u!=w and edge(u,w)in E}for u in range(n)]
    best=[]
    def rec(S,Q):
        nonlocal best
        if len(Q)>len(best):best=list(Q)
        while len(Q)+len(S)>len(best):
            x=min(S);S.remove(x);rec(S&A[x],Q+[x])
    rec(set(range(n)),[]);return best
def forest(V,E):
    R={v:v for v in V}
    def root(v):
        while R[v]!=v:v=R[v]
        return v
    for u,v in E:
        a,b=root(u),root(v)
        if a==b:return False
        R[a]=b
    return True
def maxima(n,E,holes,apices):
    # Exhaust all old induced subsets within each body, grouping by actual holes and order.
    D=[]
    for i,H in enumerate(holes):
        Q=list(range(15*i,15*i+15));A=[sum(1<<j for j,w in enumerate(Q[:k])if (w,u)in E)for k,u in enumerate(Q)]
        C0=[0]*32768;T={};m= [h-15*i for h in H]
        for mask in range(32768):
            if mask:
                b=mask.bit_length()-1;C0[mask]=C0[mask^(1<<b)]+(A[b]&mask).bit_count()
            ports=tuple(Q[p]for p in m if (mask>>p)&1)
            a=mask.bit_count()
            S=T.setdefault(ports,{})
            if a not in S or C0[mask]>S[a][0]:
                S[a]=(C0[mask],mask)
        D.append(T)
    best={};bestforest={}
    for R in it.product(*(p.keys()for p in D)):
        selected=tuple(it.chain.from_iterable(R))
        C=sum(edge(u,v)in E for Q,T in it.combinations(R,2)for u,v in it.product(Q,T))
        comb={(0,0):(0,[])}
        for T,J in zip(D,R):
            old=comb;comb={}
            for (k,c),(weight,masks)in old.items():
                for i,(m,A) in T[J].items():
                    adr=(k+i,min(2,c+int(i>len(J))))
                    if adr not in comb or comb[adr][0]<weight+m:
                        comb[adr]=(weight+m,masks+[A])
        for b in [(),(apices[0],),(apices[1],),tuple(apices)]:
            Q=selected+b;G={f for f in p2(Q)if f in E}
            ok=forest(Q,G)
            delta=sum(edge(a,h)not in E for a,h in it.product(b,selected))
            for (k,c),(weight,masks) in comb.items():
                size=k+len(b)
                if size<3:continue
                m=weight+C+k*len(b)-delta+int(len(b)==2)
                for target in [best]+([bestforest]if ok and c==2 else []):
                    if size not in target or target[size][0]<m:
                        target[size]=(m,masks,b)
    for obj in [best,bestforest]:
        for k,(m,A,b) in obj.items():
            U=[i*15+u for i,mask in enumerate(A)for u in range(15)if (mask>>u)&1]+list(b)
            assert len(U)==k and sum(edge(*f)in E for f in it.combinations(U,2))==m
    return best,bestforest
def inspect_target(z,full_audit):
    n=z['n'];E=es(z['edges']);h=z['holes'];ap=z['apices']
    assert n==47 and ap==[45,46]
    typed=('typed_groups'in z)
    C={(45,46)}
    for i in range(3):
        C.update(edge(u+15*i,v+15*i)for u,v in body())
        for j,a in enumerate(ap):
            if typed:keep=set(h[i])-set(z['typed_groups'][i][j])
            else:keep=set()
            C.update((u,a)for u in range(15*i,15*i+15)if u not in set(h[i])-keep)
    for i,j in it.combinations(range(3),2):
        if typed:
            for A,B in zip(z['typed_groups'][i],z['typed_groups'][j]):
                C.update(edge(a,b)for a,b in it.product(A,B))
        else:
            C.update(edge(a,b)for a,b in it.product(h[i],h[j]))
    assert E==C
    w=z['word10'];assert len(w)==n and set(w)==set(range(10)) and all(w[u]!=w[v]for u,v in E)
    K=clique(E,n);assert len(K)<=8
    print('abstract exact-ten graph',n,len(E),'maximum clique',len(K),'no split claimed')
    if full_audit:
        A,B=maxima(n,E,h,ap)
        assert all(m<=6*k-12 for k,(m,_,_)in A.items())
        assert all(m<=6*k-14 for k,(m,_,_)in B.items())
        print('all hereditary Euler and recorded forest-cut checks passed; minima at order >=11:',
              min((6*k-12-A[k][0],k)for k in A if k>=11),
              min((6*k-14-B[k][0],k)for k in B if k>=11))
if __name__=='__main__':
    import sys
    Q=json.loads(Path(__file__).with_name('certificate.json').read_text())
    for d in Q['native']:inspect_macro(d)
    for d in Q['targets']:inspect_target(d,'--audit' in sys.argv)
