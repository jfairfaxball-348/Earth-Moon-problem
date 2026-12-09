"""Exact small controls for signed singleton transfer and odd-wheel coefficients.
Not a graph-colourability solver. No external dependencies.
"""
from functools import lru_cache
from itertools import product, combinations
from collections import Counter


def cycle(n):
    return tuple(sum(1 << j for j in {(i-1) % n, (i+1) % n}) for i in range(n))


def transfer_survives(adj, deg, weight):
    n = len(adj)
    @lru_cache(None)
    def visit(live, ds, ws):
        active = [i for i in range(n) if live >> i & 1 and ws[i] and ds[i] <= 10]
        for i in active:
            if ds[i] < 10:
                return False
            nbrs = [j for j in range(n) if live >> j & 1 and adj[i] >> j & 1]
            if any(ds[j] < 10 or (ds[j] == 10 and ws[j] != ws[i]) for j in nbrs):
                return False
            sat = [j for j in nbrs if ds[j] == 10]
            if any(not (adj[a] >> b & 1) for a,b in combinations(sat,2)):
                return False
        # Every admissible active deletion must preserve the invariant.
        for i in active:
            d,w = list(ds),list(ws)
            for j in range(n):
                if live >> j & 1 and adj[i] >> j & 1:
                    d[j] -= 1
                    w[j] -= ws[i]
            d[i]=w[i]=0
            if not visit(live ^ (1 << i), tuple(d), tuple(w)):
                return False
        return True
    return visit((1 << n)-1,tuple(deg),tuple(weight))


def wave_controls():
    checked=0
    for n in range(4,12):
        counts=Counter()
        for r in product((0,1),repeat=n):
            ok=transfer_survives(cycle(n),[11-x for x in r],[2+x for x in r])
            assert ok == (sum(r)==0 or (sum(r)==1 and n%2==1)), (n,r,ok)
            if ok:
                counts[sum(r)]+=1
            checked+=1
        print('wave',n,'survivors',sorted(counts.items()))
    print('wave patterns checked:',checked)


def coefficient_controls():
    triples=0
    patterns=0
    for n in (5,7,9,11):
        p=Counter()
        for bits in product((0,1),repeat=n):
            ex=[0]*n
            for i,bit in enumerate(bits):
                ex[(i+bit)%n]+=1
            p[tuple(ex)]+=(-1)**sum(bits)
        def B_coeff(ex):
            total=0
            for j in range(n):
                t=list(ex); t[j]-=1
                total+=p[tuple(t)]
            return total
        pair_coeff={}
        for x,y in combinations(range(n),2):
            values=[]
            for d in range(n):
                ex=[1+(i==x)+(i==y)-(i==d) for i in range(n)]
                got=B_coeff(ex)
                if d in (x,y):
                    expect=0
                else:
                    a,b=x,y
                    if (d-a)%n > (b-a)%n:
                        a,b=b,a
                    expect=(-1)**((b-d)%n) if (a-b)%n%2==0 else 0
                assert got==expect,(n,x,y,d,got,expect)
                values.append(got)
                triples+=1
            pair_coeff[x,y]=values
        for mask in range(1<<n):
            S=[i for i in range(n) if mask>>i&1]
            if len(S)<3: continue
            gaps=[(S[(j+1)%len(S)]-S[j])%n for j in range(len(S))]
            co=[sum(pair_coeff[x,y][d] for d in S) for x,y in combinations(S,2)]
            # The integer proof is stronger than this finite audit; the unit
            # witness rules out the pattern in any field.
            if not all(g%2 for g in gaps): assert any(abs(c)==1 for c in co),(n,S,co)
            else: assert all(c==0 for c in co),(n,S,co)
            patterns+=1
        print('odd coefficient',n,'all ordered-deficit targets and binary supports PASS')
    print('coefficient targets checked:',triples,'mark patterns checked:',patterns)


if __name__=='__main__':
    wave_controls()
    coefficient_controls()
