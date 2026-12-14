from pathlib import Path
import json,itertools as I

def e(a,b):return tuple(sorted((a,b)))
def K(V):return set(I.combinations(sorted(V),2))
def join(A,B):return {e(a,b)for a,b in I.product(A,B)}
def proper(E,n,w,k):
 assert len(w)==n and all(0<=a<k for a in w)
 assert all(w[u]!=w[v]for u,v in E)
def rot(P,R,n):
 assert len(R)==n and all(len(x)==len(set(x))for x in R)
 T={(u,v)for u,N in enumerate(R)for v in N}
 assert T=={(a,b)for u,v in P for a,b in ((u,v),(v,u))}
 C=set(range(n));U=set(T)
 while C:
  j=min(C);S={j};C.remove(j);Q=[j]
  for v in Q:
   for u in R[v]:
    if u in C:C.remove(u);S.add(u);Q.append(u)
  if len(S)==1:continue
  F=0;E0=sum(len(R[v])for v in S)//2
  for v in S:
   for u in R[v]:
    if (v,u) not in U:continue
    F+=1;t=(v,u);i,j=t
    while (i,j) in U:
     U.remove((i,j));i,j=j,R[j][(R[j].index(i)-1)%len(R[j])]
    assert (i,j)==t
  assert len(S)-E0+F==2
 assert not U


def draw(d):
 n=d['n'];E=set(map(tuple,d['edges']));P=[set(map(tuple,p))for p in d['pages']]
 assert all(0<=a<b<n for a,b in E) and len(E)==len(d['edges'])
 assert len(P)==2 and not P[0]&P[1] and P[0]|P[1]==E
 for p,r in zip(P,d['rot']):rot(p,r,n)
 proper(E,n,d['word9'],9)
 return E,P

def tally(F,J):
    from functools import lru_cache
    U=list(sorted(set(range(19))-{5})); S=list(range(20,27))
    N=[sum(1<<j for j,v in enumerate(U) if e(u,v) in F)for u in U]
    mask=(1<<len(U))-1
    def independent(Y,T=0):
        yield T
        while Y:
            b=Y&-Y;Y-=b
            yield from independent(Y&~N[b.bit_length()-1],T|b)
    menus=[list(independent(sum(1<<j for j,u in enumerate(U)if e(u,v) not in F)))for v in S]
    Jm=[sum(1<<j for j,u in enumerate(U)if u in T)for T in J]
    def count(opt):
        opt=sorted(opt,key=len)
        cover=[0]*8
        cap=[0]*8
        for i in reversed(range(7)):
            if not opt[i]:return 0
            u=0
            for m in opt[i]:u|=m
            cover[i]=cover[i+1]|u
            cap[i]=cap[i+1]+max(m.bit_count() for m in opt[i])
        last=set(opt[-1])
        @lru_cache(None)
        def f(i,U):
            if i==7:return int(U==0)
            if U&~cover[i] or U.bit_count()>cap[i]:return 0
            if i==6:return int(U in last)
            return sum(f(i+1,U^K) for K in opt[i]if (U&K)==K)
        return f(0,mask)
    narrow=[[K for K in M if all(v in A or K&B for A,B in zip(J,Jm))]for v,M in zip(S,menus)]
    return count(menus),count(narrow)

def verify(d):
    p=d['source']; F,PP=draw(p); E,PE=draw(d)
    assert p['n']==27 and d['n']==29
    H={q for q in E if q[1]<27}; cut={(h,tuple(q))for h,q in d['cuts']}
    assert all(q[0]<19<q[1] and q in PP[h] for h,q in cut)
    assert all({q for q in Z if q[1]<27}==PP[h]-{q for b,q in cut if b==h} for h,Z in enumerate(PE))
    assert K(range(19,27))<=H and join([19],range(19))<=H and {(2,5),(2,6)}<=H
    assert not rank8_colouring_of_cone(F)
    T=K([5,27,28]);assert T<=E and not join([19],[27,28])&E
    S=[{u for u,v in E-T if v==x and u<27}for x in (27,28)]
    for w in d['strict']:
        proper(F,27,w,9)
        assert w[19]==8 and w[5]==7 and {v for v in range(19) if w[v]==7}=={5}
        assert all({w[u]for u in a}==set(range(7)) for a in S)
        for t in T:
            ext=[8,8]if t==(27,28)else ([7,8]if t==(5,27)else [8,7])
            proper(E-{t},29,w+ext,9)
    x=tally(F,S);y=tally(H,S)
    assert 0<x[1]<x[0] and 0<y[1]<y[0]
    if 'counts' in d:assert [list(x),list(y)]==d['counts']
    print('rank is exactly nine by the retained A cone and proper nine-word')
    print('native triangle',len(E),list(map(len,PE)),'singleton-5 exact counts:',x,y,'supports',list(map(sorted,S)))
def rank8_colouring_of_cone(F):
    # An 8-colouring of the cone would give <=7 independent classes in the body.
    W=set(range(19)); adj={v:{u for u in W if e(u,v) in F}for v in W}
    def fit(U,left):
        if not U:return True
        if not left:return False
        x=max(U,key=lambda v:len(U&adj[v]))
        def independent(S,T):
            if not S:
                yield T;return
            y=min(S);S=S-{y}
            yield from independent(S-adj[y],T|{y})
            yield from independent(S,T)
        return any(fit(U-T,left-1) for T in independent(U-{x}-adj[x],{x}) if not any(not(adj[y]&T)for y in U-T))
    return fit(W,7)
if __name__=='__main__':
    verify(json.loads(Path(__file__).with_name('graph.json').read_text()))
