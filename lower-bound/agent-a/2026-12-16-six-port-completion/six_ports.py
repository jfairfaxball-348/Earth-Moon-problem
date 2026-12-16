"""Exact all-distinct local chord completion for two fixed simple facial disks."""
from itertools import combinations, permutations
from collections import Counter
import argparse, json

def cross(e,f,r):
    if len(set(e+f))!=4:return False
    a,b=sorted(r[u]for u in e);c,d=sorted(r[u]for u in f)
    return a<c<b<d or c<a<d<b

def graph(order0,order1,present=()):
    n=len(order0); assert len(set(order0))==n and set(order0)==set(order1) and len(order1)==n
    P={tuple(sorted(e))for e in present}
    C=set(combinations(sorted(order0),2));assert P<=C
    R=[{u:i for i,u in enumerate(s)} for s in (order0,order1)]
    def diagonal(e,r):
        return (r[e[0]]-r[e[1]])%n not in (1,n-1)
    # A boundary-near chord never crosses another chord on its page.
    S=sorted(e for e in C-P if all(diagonal(e,r)for r in R))
    G=[[sum(1<<j for j,f in enumerate(S)if cross(e,f,r))for e in S] for r in R]
    return S,G

def completion(order0,order1,present=()):
    S,G=graph(order0,order1,present);n=len(S)
    P={tuple(sorted(e))for e in present}
    missing=set(combinations(sorted(order0),2))-P
    # Literal (i,p) says edge i belongs to page p. Crossing there implies (j,1-p).
    A=[[]for _ in range(2*n)];B=[[]for _ in A]
    for p in (0,1):
      for i,g in enumerate(G[p]):
       for j in range(n):
        if g>>j&1:
         u=2*i+p;v=2*j+1-p;A[u].append(v);B[v].append(u)
    out=[];seen=set()
    def dfs(u):
        seen.add(u)
        for v in A[u]:
            if v not in seen:dfs(v)
        out.append(u)
    for u in range(2*n):
        if u not in seen:dfs(u)
    comp={}
    def mark(u,k):
        comp[u]=k
        for v in B[u]:
            if v not in comp:mark(v,k)
    for u in reversed(out):
        if u not in comp:mark(u,len(comp))
    if any(comp[2*i]==comp[2*i+1]for i in range(n)):return None
    D=[[],[]]
    for i,e in enumerate(S):D[int(comp[2*i+1]>comp[2*i])].append(e)
    for u,v in sorted(missing-set(S)):
        a,b=(order0.index(z)for z in (u,v))
        D[0 if (a-b)%len(order0) in (1,len(order0)-1) else 1].append((u,v))
    assert set(D[0]+D[1])==missing and len(D[0])+len(D[1])==len(missing)
    for p,o in enumerate((order0,order1)):
        r={u:i for i,u in enumerate(o)}
        assert not any(cross(e,f,r)for e,f in combinations(D[p],2))
    return D

def independent_table(S,G):
    # Enumerate all allocations of common diagonals, allowing omissions.
    ok=set()
    def rec(i,a,b):
        if i==len(S):ok.add(a|b);return
        rec(i+1,a,b)
        if not (a&G[0][i]):rec(i+1,a|(1<<i),b)
        if not (b&G[1][i]):rec(i+1,a,b|(1<<i))
    rec(0,0,0);return ok

def census(n,path=None):
    assert 4<=n<=7
    base=tuple(range(n)); table=[];counts=Counter();good0=0
    for q in permutations(range(1,n)):
        if q[0]>q[-1]:continue
        o=(0,)+q;S,G=graph(base,o);ok=independent_table(S,G);full=(1<<len(S))-1
        good0+=full in ok
        bad=len(range(full+1))-len(ok);counts[len(S),bad]+=1
        delete=[]
        for a in sorted(ok):
            if all(a|(1<<i) not in ok for i in range(len(S)) if not (a>>i&1)):
                delete.append([S[i]for i in range(len(S))if not (a>>i&1)])
        for a in range(full+1):
            p=[S[i]for i in range(len(S))if not (a>>i&1)]
            assert (completion(base,o,p)is not None)==(a in ok)
        table.append({'second_order':o,'common_diagonals':S,'minimal_preexisting_edges':delete,'bad_subsets':bad})
    if path:
        with open(path,'w')as f:json.dump(table,f,separators=(',',':'));f.write('\n')
    print(n,'orders',len(table),'full completable',good0,'tested distinct common-diagonal subsets',sum(1<<len(t['common_diagonals'])for t in table))
    print('common diagonals, bad subsets : orders',sorted(counts.items()))
    return table
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('n',type=int,nargs='?',default=6);p.add_argument('--json');a=p.parse_args();census(a.n,a.json)
