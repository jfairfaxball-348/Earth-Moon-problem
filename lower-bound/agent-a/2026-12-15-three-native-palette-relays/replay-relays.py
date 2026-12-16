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
def get(name):return json.loads((root/name).read_text())
def E(D):return set(map(tuple,D['edges']))
def proper(w,A,n,k):
    assert len(w)==n and all(0<=u<k for u in w) and all(w[a]!=w[b]for a,b in A)
def plus(old,new,site,move):
    n=old['n'];assert new['n']==n+1
    A=E(new);P=[set(map(tuple,p))for p in old['pages']]
    Q=[set(map(tuple,p))for p in new['pages']]
    wanted=P[0]|P[1]|{(u,n)for u in new['taps']}
    assert len(set(new['taps']))==8 and wanted==A and len(A)==len(new['edges'])
    assert not Q[0]&Q[1] and Q[0]|Q[1]==A
    P[0].remove(move);P[1].add(move)
    assert P==[{e for e in q if e[1]<n}for q in Q]
    assert new['copy_of']==site
    assert set(new['taps'])&set(range(15))==set(range(8,15))-{site}
    assert len(new['rot'])==2 and all(0<=a<b<=n for a,b in A)
    for q,r in zip(Q,new['rot']):faces(n+1,q,r)
    N=[set()for _ in range(n+1)]
    for a,b in A:N[a].add(b);N[b].add(a)
    def clique(S,k):
        S=set(S)
        while len(S)>=k:
            v=S.pop()
            if k==1 or clique(S&N[v],k-1):return True
        return False
    assert not clique(range(n+1),8)
    assert all(not clique(N[a]&N[b],7)for a,b in combinations(range(n+1),2)if b not in N[a])
    assert len(set(new['independent']))>=4 and all(tuple(sorted(e))not in A for e in combinations(new['independent'],2))
    proper(new['word8'],A,n+1,8);proper(new['word9'],A,n+1,9)
    return set(new['taps'])&set(range(15,25))
b=get('base-fresh.json');v=[get(f)for f in ['emitter.json','dual-copy.json','third.json']]
anchors=[plus(o,a,u,e)for o,a,u,e in zip([b]+v,v,[11,8,9],[(8,12),(10,12),(11,14)])]
assert anchors==[{16,21},{16,19},{18,20}]
assert len(E(v[-1]))==144 and list(map(len,v[-1]['pages']))==[69,75]
assert all((a,d)not in E(v[-1])for a,d in combinations([25,26,27],2))
A=E(b);V=list(range(15,25));K=[{w for u,w in A if u==i and w>=15}for i in range(15)]
assert {e for e in A if e[1]<15}==set(combinations(range(1,8),2))|set(combinations(range(8,15),2))|{(0,u)for u in range(1,15)if u not in {7,11,13}}
edge={e for e in A if e[0]>=15}
counts=Counter();two=[];three=[]
def domains(L,vs):
    out=[]
    for u in vs:
        foo=[]
        for h in bits(L[u]):
            q=L[:];q[u]=h
            if models(q,[11,13]):foo.append(h.bit_length()-1)
        out.append(set(foo))
    return out
for s in parts('',10):
    if max(s)>'8':continue
    w=dict(zip(V,map(int,s)))
    if any(w[a]==w[d]for a,d in edge):continue
    F=[{w[u]for u in q}for q in K];C=set.intersection(*F)
    if len(C)!=2 or any({w[u]for u in t}!=C for t in anchors[:2]):continue
    L=[511^sum(1<<d for d in x)for x in F];state=models(L,[11,13])
    q3={w[u]for u in anchors[2]}==C
    counts['two-eligible']+=1
    counts['three-eligible']+=q3
    if not state:continue
    counts['two-lift']+=1;counts['three-lift']+=q3
    d=domains(L,[11,8,9]if q3 else[11,8]);named=set(w.values())
    if not (d[0]|d[1])&named:two.append(s)
    if q3 and not set.union(*d)&named:three.append(s)
assert counts=={'two-eligible':390,'three-eligible':127,'two-lift':329,'three-lift':111}
assert len(two)==21 and three==['0010111212','0011101212','0111222120','0111222220','0112212120']
for n,k in [(1,'0012212345'),(2,'0012212345'),(3,'0010111212')]:
    d=v[n-1];w=d['word9'];assert k==''.join(str(w[u])for u in V)
    assert all(w[25+j]==w[u]for j,u in enumerate([11,8,9][:n]))
    if n==3:assert len({w[u]for u in [25,26,27]})==3 and not {w[u]for u in [25,26,27]}&{w[u]for u in V}
# Structural soundness: every old nine-word extends independently at
# each new degree-eight receiver. Under the two-cover/two-tap condition,
# its six right wing neighbours use all allowable clique hues but one.
print(dict(counts),'fresh pairs:',len(two),'fresh triples:',three)
