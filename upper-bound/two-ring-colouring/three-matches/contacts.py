from itertools import combinations,permutations,product,combinations_with_replacement
from collections import Counter
import json
def canon(p):
 # contact enters as sorted list of n codes, each bit a vertex assigned to one of the t contacts
 t=len(p)
 A=sorted(set().union(*(set(L[1]) for L in p)))
 d=tuple(sorted(sum(1<<i for i,L in enumerate(p) if v in L[1])for v in A))
 return min((tuple(p[x][0]^b for x in pi),tuple(sorted(sum(((v>>x)&1)<<i for i,x in enumerate(pi))for v in d))) for pi in permutations(range(t))for b in [0,1])
def unpack(key):
 pages,codes=key
 return tuple((l,tuple(i for i,c in enumerate(codes)if c>>k&1))for k,l in enumerate(pages))
def requests(key):
 p=unpack(key)
 return [frozenset(e for l,T in p if l==j for e in combinations(T,2)) for j in [0,1]]+[tuple(T for l,T in p if l==j and len(T)==3)for j in [0,1]]
def triples():
 for s in range(3,9):
  Z=set()
  for T in combinations_with_replacement(combinations(range(s),3),3):
   if T[0]!=(0,1,2)or len(set().union(*T))!=s:continue
   for B in [(0,0,0),(0,0,1),(0,1,0),(1,0,0)]:
    Z.add(canon(tuple(zip(B,T))))
  yield s,Z

from blocks import data,check_layers,partitions,norm,order,lru_cache
from pathlib import Path

def certificate_key(r,L):
    return str((r,)+tuple(order(x) for x in L))

def check_rotation(r,edges,trips,rows):
    # Connected simple graph, includes a fresh centre per ordered request.
    n=r+len(trips)
    assert n==len(rows)
    for i,row in enumerate(rows):
        assert row and len(set(row))==len(row)
        assert all(0<=j<n and i!=j and i in rows[j] for j in row)
    assert all(j in rows[i] for i,j in edges)
    for i,t in enumerate(trips):
        assert len(set(t))==3 and set(t)<=set(range(r))
        assert set(combinations(t,2))<=set(edges)
        assert set(rows[r+i])==set(t)
    seen={0}
    for _ in range(n):
        seen.update({j for i in seen for j in rows[i]})
    assert len(seen)==n
    darts={(i,j) for i,row in enumerate(rows) for j in row}
    e=len(darts)//2
    faces=0
    while darts:
        faces+=1
        a=b=next(iter(darts))
        while b in darts:
            darts.remove(b)
            x,y=b
            b=(y,rows[y][rows[y].index(x)-1])
        assert b==a
    assert n-e+faces==2

def verifier():
    proofs=json.loads(Path('skeletons.json').read_text())
    checked=set()
    def positive(r,L):
        if r<=2:
            assert not L[2] and not L[3]
            return True
        k=certificate_key(r,L)
        if k not in proofs:
            return False
        if k not in checked:
            R=proofs[k]
            assert len(R)==2
            for j in (0,1):
                check_rotation(r,L[j],order(L[j+2]),R[j])
            assert all(i in R[0][j] or i in R[1][j] for i,j in combinations(range(r),2))
            checked.add(k)
        return True
    return positive,checked,proofs

def project(S,w,D,I):
    ranks={x:i for i,x in enumerate(sorted(I))}
    d={v:ranks[x] for v,x in zip(S,w) if x in ranks}
    def group(A):
        return [order(d[v] for v in e) for e in A if set(e)<=d.keys()]
    return tuple(frozenset(group(A)) if j<2 else order(group(A)) for j,A in enumerate(D))

def packs(t,L):
    def one(i):
        return [(set(e),None) for e in L[i]]+[(set(f),(i,j)) for j,f in enumerate(L[i+2])]
    choices={(a,b) for p,a in one(0) for q,b in one(1) if len(p|q)==t}
    assert (None,None) not in choices
    @lru_cache(None)
    def go(U):
        return max([0]+[1+go(U|(frozenset((x,y))-{None})) for x,y in choices
                        if x not in U and y not in U])
    return go(frozenset())

def run(positive):
    counts=[]
    for r,Z in triples():
        counts.append(len(Z))
        for k in sorted(Z):
            if r==3 and k[0]==(0,0,0):
                continue
            assert positive(r,requests(k)), (r,k)
    assert counts==[2,5,11,12,8,3]
    print('Tripod patterns on 3 to 8 labels',counts,'with 40 positive certificates')
    ids=[1,2,3,6,9,10]
    assert len(data['rows'])==6
    for j,x in zip(ids,data['rows']):
        n,P,F=check_layers(x['block'])
        k=x['layer']-1
        S=x['S']
        assert len(S)==len(set(S))==7
        W=sorted({norm(w,S) for w in partitions(n,P[0]|P[1])})
        assert W==sorted(map(tuple,x['patterns']))
        D=[frozenset(t for t in A if set(t)<=set(S)) for A in P+F]
        # If a mandatory pair is absent, so is every triple containing it.
        A,B=[set(map(tuple,x[g])) for g in ('required_pairs','required_triples')]
        assert A<=D[k] and B<=D[k+2]
        for h,Y in [(k,A),(k+2,B)]:
            for t in sorted(Y):
                C=D[:]
                C[h]=C[h]-{t}
                if h==k:
                    C[k+2]=frozenset(q for q in C[k+2] if not set(t)<=set(q))
                assert any(positive(len(set(w)),project(S,w,C,set(w))) for w in W)
        minimum=min(l+len(A-{e for f in Y for e in combinations(f,2)})
                    for l in range(len(D[k+2])+1) for Y in combinations(D[k+2],l)
                    if B<=set(Y))
        assert minimum==6
        left=Counter()
        for w in W:
            r=len(set(w))
            assert r in [5,6]
            for t in range(r+1):
                for I in combinations(range(r),t):
                    L=project(S,w,D,I)
                    if positive(t,L):
                        continue
                    assert t>=5
                    H=[frozenset(e for f in L[i+2] for e in combinations(f,2)) for i in [0,1]]
                    if t==5:
                        assert positive(t,H+list(L[2:]))
                    bound=packs(t,L)
                    assert bound<9-t
                    left[t,bound]+=1
        print('Row',j,'classes',sorted(len(set(w)) for w in W),
              'pairs, triples, faces',len(A),len(B),minimum,'remaining (t, capacity)',dict(left))
if __name__=='__main__':
    positive,checked,proofs=verifier()
    run(positive)
    assert checked==set(proofs)
    print(len(checked),'two-layer certificates independently checked')
