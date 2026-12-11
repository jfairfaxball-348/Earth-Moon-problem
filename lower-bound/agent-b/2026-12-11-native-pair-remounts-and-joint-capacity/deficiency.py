"""Exact nine-colour type quotas, and sparse match-cap bottleneck design."""
from itertools import combinations
from heapq import heappush,heappop
from collections import defaultdict
W=[(3,3,5,3,5,3,5,3,5),(3,4,4,3,5,3,5,3,5),(3,4,4,4,4,3,5,3,5)]
N=9
T=[{(i+2*j)%N for j in range(4)} for i in range(N)]
def quota(w,t):
    z=[wi-int(i in t)for i,wi in enumerate(w)];a=[0]
    for i in range(N-1):a.append(a[-1]-z[i]+z[(i-2)%N])
    b=8-sum(a)
    if b%N:return
    a=[q+b//N for q in a]
    if min(a)<0:return
    assert [sum(aa for q,aa in zip(T,a)if i in q)for i in range(N)]==z
    return a
def options(w,k8=False):
    Q=[(set(t),quota(w,t)) for t in combinations(range(N),3)
       if all((i-j)%N not in [1,8]for i,j in combinations(t,2))]
    Q=[(t,a)for t,a in Q if a is not None];P=[]
    for u,v in combinations(range(N),2):
        if (u-v)%N in [1,8]:continue
        X={u,v};S=[sum(k for R,k in zip(T,a)if X<=R)+int(X<=t)for t,a in Q]
        for b in range(min(w[u],w[v])):
            mid=({(u+1)%N,(u-1)%N}&{(v+1)%N,(v-1)%N})
            clique=w[u]+w[v]-b+sum(w[i]for i in mid)
            if k8 and clique>8:continue
            hit=sum(1<<i for i,s in enumerate(S)if s>b)
            if hit:P.append(((min(w[u],w[v])-b)*max(w[u],w[v]),(u,v,b),hit))
    return Q,P
def cheapest(Q,P,limit):
    goal=(1<<len(Q))-1;q=[(0,0,())];best={}
    while q:
        d,k,S=heappop(q)
        if k in best:continue
        best[k]=d
        if k==goal:return d,S
        for a,p,h in P:
            u=k|h
            if u not in best and u!=k and d+a<=limit:
                heappush(q,(d+a,u,S+(p,)))
def main():
    for w in W:
        Q,P=options(w)
        m=sum(w[i]*w[(i+1)%9]+w[i]*(w[i]-1)//2 for i in range(9))
        print(w,'9-type modes',len(Q),'original size',m,'cheapest bottleneck plan',cheapest(Q,P,35),flush=True)
        Q,S=options(w,True)
        print('individually K9-free plan',cheapest(Q,S,198-m),flush=True)
        print('cheap permitted threats',sorted([(a,-k.bit_count(),p)for a,p,k in S])[:7],flush=True)
if __name__=='__main__':main()
