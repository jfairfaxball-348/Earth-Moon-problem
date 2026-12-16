"""Recompute planar rotations, nine-colouring, and literal comparison cuts."""
from itertools import product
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

from itertools import combinations
from collections import Counter
from functools import lru_cache
root=Path(__file__).resolve().parent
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
def check(f):
    D=json.loads((root/f).read_text());n=D['n'];A=set(map(tuple,D['edges']));P=[set(map(tuple,p))for p in D['pages']]
    assert len(A)==len(D['edges']) and len(P)==len(D['rot'])==2 and not P[0]&P[1] and A==P[0]|P[1]
    for p,r in zip(P,D['rot']):faces(n,p,r)
    assert n==22 and all(0<=a<b<n for a,b in A)
    V=D['guards'];assert V==list(range(15,22))
    O=list(map(tuple,D['output_pairs']));assert O[-1]==(7,11) and all(a==0 and b in [8,9,10,12,13,14] for a,b in O[:-1])
    assert not A&set(O) and len(O) in (2,3)
    C={e for e in A if e[1]<15}
    clique=lambda X:set(combinations(X,2))
    assert C==clique(range(1,8))|clique(range(8,15))|{(0,u)for u in range(1,15)if u not in {7,11,*[v for _,v in O[:-1]]}}
    N=[{v if u==a else u for u,v in A if a in (u,v)}for a in range(n)]
    G=set(V); K=[N[u]&G for u in range(15)]; J=[11]+[v for _,v in O[:-1]]
    cf={e for e in A if e[0]>=15}
    assert cf=={(15,17),(15,19),(18,20)}
    def covers(w):
        return set.intersection(*({w[u]for u in q}for q in K))
    def flags(w):
        return ''.join(str(int(w[u]==w[v]))for u,v in O)
    Cnt=Counter();res={}
    for slot in parts('',len(V)):
        p=dict(zip(V,map(int,slot)))
        if any(p[u]==p[v]for u,v in cf):continue
        L=[511^sum(1<<d for d in {p[v]for v in k})for k in K]
        k=len(covers(p));m=models(L,J);res[slot]=m
        Cnt[k,m]+=1
        assert k<2 or all(v.count('1')==1 for v in m)
        if k==2:assert len(m)==len(O)
        if k>=3:assert not m
    if len(O)==2:
        assert Cnt==Counter({
             (0,('00','01','10','11')):214,
             (1,('00','01','10')):5,
             (1,('00','01','10','11')):159,
             (2,('01','10')):30,
             (3,()):1})
    trigger=D['trigger'];assert trigger=='0110110' and len(covers(dict(zip(V,map(int,trigger)))))==2
    found=set()
    for w in D['trigger_words']:
        assert len(w)==n and all(0<=x<9 for x in w) and all(w[u]!=w[v]for u,v in A)
        assert ''.join(str(w[u])for u in V)==trigger
        sig=flags(w);assert sig.count('1')==1;found.add(sig)
    assert found==set(res[trigger]) and len(found)==len(O) and D['word9']in D['trigger_words']
    # In the displayed split each deleted pair is still drawable as
    # a chord in a face containing at least one actual guard port.
    def boundaries(r):
        Z={(i,j)for i,q in enumerate(r)for j in q}
        while Z:
            a,b=s=min(Z);w=[]
            while (a,b) in Z:
                Z.remove((a,b));w.append(a)
                a,b=b,r[b][r[b].index(a)-1]
            assert (a,b)==s
            yield set(w)
    exposure=[[j for j,r in enumerate(D['rot'])if any(set(e)<=q and q&G for q in boundaries(r))]for e in O]
    assert all(exposure)
    print(f,n,len(A),list(map(len,P)),dict(sorted(Cnt.items())),'guard-face output pages',exposure)
    return D
B=check('binary-switch.json')
T=check('ternary-switch.json')
