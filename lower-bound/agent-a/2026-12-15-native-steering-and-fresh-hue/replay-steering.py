"""Recompute planar rotations, nine-colouring, and literal comparison cuts."""
from itertools import product
from collections import Counter
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import json,sys

def faces(n,P,R):
    assert len(R)==n and all(len(row)==len(set(row)) for row in R)
    D={(u,v) for u,row in enumerate(R) for v in row}
    assert D=={(u,v) for a,b in P for u,v in ((a,b),(b,a))}
    todo=set(range(n))
    while todo:
        q=[min(todo)];todo.remove(q[0])
        for u in q:
            for v in R[u]:
                if v in todo:todo.remove(v);q.append(v)
        if len(q)==1:continue
        F={(u,v) for u in q for v in R[u]};m=len(F)//2;k=0
        while F:
            x,y=start=min(F);k+=1
            while (x,y) in F:
                F.remove((x,y));x,y=y,R[y][(R[y].index(x)-1)%len(R[y])]
            assert (x,y)==start
        assert len(q)-m+k==2

def parts(p,k):
    if len(p)==k:
        yield p;return
    for h in range(max(map(int,p),default=-1)+2):yield from parts(p+str(h),k)
def bits(M):
    while M:
        b=M&-M;M^=b;yield b
@lru_cache(maxsize=200000)
def match(todo,available):
    if not todo:return True
    if len(todo)>available.bit_count():return False
    u=min(todo,key=lambda v:(v&available).bit_count());M=u&available
    z=list(todo);z.remove(u)
    return any(match(tuple(z),available^b)for b in bits(M))
def models(L,J):
    wing=tuple(i for i in range(8,15)if i not in J)
    out=set()
    for z in bits(L[0]):
      for x in bits(L[7]):
        if not match(tuple(L[1:7]),511&~(z|x)):continue
        def right(h,used,flags):
            if h==len(J):
                if match(tuple(L[i]for i in wing),511&~(z|used)):out.add(flags[1:]+flags[0])
                return
            for y in bits(L[J[h]]&~used):
                f=(x==y)if h==0 else(z==y)
                right(h+1,used|y,flags+str(int(f)))
        right(0,0,'')
    return tuple(sorted(out))
root=Path(__file__).resolve().parent
B=json.loads((root/'fourth-cover-native.json').read_text())
M=dict(zip(range(1,8),[8,9,10,12,13,14,11]))
M.update({b:a for a,b in list(M.items())})
M.update({a:a for a in [0,*range(15,25)]})
def E(d):return set(map(tuple,d['edges']))
def chk(d,name):
    n=d['n'];assert n==25
    A=E(d);P=[set(map(tuple,p))for p in d['pages']]
    assert len(A)==120 and len(A)==len(d['edges']) and len(P)==len(d['rot'])==2 and A==P[0]|P[1] and not P[0]&P[1]
    assert all(0<=u<v<n for u,v in A)
    for p,r in zip(P,d['rot']):faces(n,p,r)
    m=M if d['orientation']=='mirror'else dict(enumerate(range(n)))
    OP=[{tuple(sorted(m[u]for u in e))for e in p}for p in B['pages']]
    O=list(map(tuple,d['removed']));g=tuple(d['readout']);j=d['readout_page']
    assert len(O)==2 and O[0][0]==0 and O[1]==(7,11) and g not in OP[0]|OP[1] and g[0]<15<=g[1]
    assert P==[(p-set(O))|({g}if k==j else set())for k,p in enumerate(OP)]
    C=A-{g};u=O[0][1]
    N=[{v if a==i else a for a,v in A if i in (a,v)}for i in range(n)]
    K=[S&set(range(15,n))for S in N[:15]]
    def pairs(V):return set(combinations(sorted(V),2))
    H=pairs(range(1,8))|pairs(range(8,15))|{(0,i)for i in range(1,15)if i not in {7,11,u}}
    assert {e for e in A if e[1]<15}==H
    def clique(S,k):
        S=set(S)
        while len(S)>=k:
            v=S.pop()
            if k==1 or clique(S&N[v],k-1):return True
        return False
    assert not clique(range(n),8)
    assert all(not clique(N[a]&N[b],7)for a,b in combinations(range(n),2)if b not in N[a])
    assert len(set(d['independent']))>=4 and not pairs(d['independent'])&A
    def proper(w,A):
        assert len(w)==n and all(0<=c<9 for c in w) and all(w[a]!=w[b]for a,b in A)
    proper(d['word9'],A)
    guards=list(range(15,n)); cv={e for e in A if e[0]>=15}
    found={};count=Counter();domains={}
    for s in parts('',10):
        if max(s)>'8':continue
        w=dict(zip(guards,map(int,s)))
        if any(w[a]==w[b]for a,b in cv):continue
        F=[{w[v]for v in T}for T in K]
        K0=[T if i!=g[0] else T-{g[1]} for i,T in enumerate(K)]
        F0=[{w[v]for v in T}for T in K0]
        if len(set.intersection(*F0))!=2:continue
        L=[511^sum(1<<c for c in T)for T in F]
        post=models(L,[11,u])
        L=[511^sum(1<<c for c in T)for T in F0]
        pre=models(L,[11,u])
        assert set(post)<=set(pre) and all(p.count('1')==1 for p in post)
        count[pre,post]+=1
        if len(pre)==2 and len(post)==1:
            found.setdefault(post[0],[]).append(s)
        if s in d['examples']:
            F0=[511^sum(1<<c for c in T)for T in F]
            a,b=O[post[0].index('1')]
            opts=[]
            for c in bits(F0[a]):
                T=F0[:];T[a]=c
                if models(T,[11,u]):opts.append(c.bit_length()-1)
            domains[s]=opts
            z,x,y=d['examples'][s]
            for w0,k in [(z,A),(x,C|{O[0]}),(y,C|{O[1]})]:
                proper(w0,k);assert ''.join(str(w0[v])for v in guards)==s
            assert ''.join(str(int(z[a]==z[b]))for a,b in O)==post[0]
    assert found==d['steered'] and sum(count.values())==1848
    if name=='bidirectional':
        assert {k:len(v)for k,v in found.items()}=={'01':36,'10':3}
    else:
        assert {k:len(v)for k,v in found.items()}=={'01':50}
        assert domains['0012212345']==[6,7,8]
    print(name,'steered',{k:len(v)for k,v in found.items()},'example equal-hue domains',domains)
    print('before → after:',dict(sorted(count.items())))
for kind in ['bidirectional','fresh']:
    chk(json.loads((root/(kind+'.json')).read_text()),kind)
