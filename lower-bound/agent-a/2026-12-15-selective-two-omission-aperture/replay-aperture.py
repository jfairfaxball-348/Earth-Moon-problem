"""Standard-library replay for the standalone selective aperture."""
from collections import Counter
from itertools import combinations, product
import json
from pathlib import Path

def verify_rot(n,p,R):
    assert len(R)==n and all(len(set(row))==len(row)>0 for row in R)
    D={(u,v) for u,row in enumerate(R) for v in row}
    assert D=={d for u,v in p for d in [(u,v),(v,u)]}
    seen={0}; frontier=[0]
    for u in frontier:
        for v in R[u]:
            if v not in seen:seen.add(v);frontier.append(v)
    assert len(seen)==n
    f=0
    while D:
        a,b=start=min(D);f+=1
        while (a,b) in D:
            D.remove((a,b));a,b=b,R[b][(R[b].index(a)+1)%len(R[b])]
        assert (a,b)==start
    assert n-len(p)+f==2
    return f

def main():
    d=json.loads(Path(__file__).with_name('selective-aperture.json').read_text())
    S=set(range(5)); C=set(range(5,10)); rim=tuple(sorted(C)); x,y=10,11
    A={e for e in combinations(sorted(S),2) if e!=(0,1)}
    A|={(i,j) for i in S for j in C}
    A|={(5,9)}|{(i,i+1) for i in range(5,9)}
    A|={(v,x) for v in S|C}|{(v,y) for v in (S|C|{x})-{0,5}}
    assert d['n']==12 and d['status']=='CONTROL' and d['omitted']==[0,5]
    assert A==set(map(tuple,d['edges'])) and len(A)==len(d['edges'])==58
    assert {tuple(sorted(missing)) for U in combinations(range(12),9) for missing in [set(combinations(U,2))-A] if len(missing)<=1}=={((6,8),),((7,9),)}
    P=[set(map(tuple,p)) for p in d['pages']]
    assert len(P)==len(d['rot'])==2 and not P[0]&P[1] and P[0]|P[1]==A
    assert [verify_rot(12,p,r) for p,r in zip(P,d['rot'])]==[18,20]
    for k in (8,9):
        w=d[f'word{k}']
        assert len(w)==12 and set(w)==set(range(k)) and all(w[u]!=w[v] for u,v in A)
    # Exhaust all rim words up to colour names. Guards and rim have disjoint palettes.
    counts=Counter()
    for c in product(range(5),repeat=5):
        if tuple(dict.fromkeys(c))!=tuple(range(len(set(c)))):continue
        if any(c[i]==c[(i+1)%5] for i in range(5)):continue
        for g in ([0,0,1,2,3],[0,1,2,3,4]):
            h=len(set(g));w=list(g)+[j+h for j in c];r=len(set(w))
            if r>8:continue
            w+=[r] # x's hue, without loss of generality
            allowed=set(range(9))-{w[u] for u in range(11) if (u,y) in A}
            expect=set(range(r+1,9))
            if h==5:expect.add(w[0])
            if c.count(c[0])==1:expect.add(w[5])
            assert allowed==expect
            counts[h,len(set(c)),len(allowed)]+=1
    assert dict(counts)=={(4,3,1):4,(4,3,2):1,(4,4,0):2,(4,4,1):3,(5,3,1):4,(5,3,2):1}
    print('12/58 [28+30], exact eight; 13/15 nine-colour aperture profiles lift:',dict(sorted(counts.items())))

if __name__=='__main__':main()
