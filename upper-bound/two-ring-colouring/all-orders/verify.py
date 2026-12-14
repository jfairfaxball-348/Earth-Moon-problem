"""Replay exact profile tests and verify the 162-vertex colouring example."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from functools import lru_cache
import json
from pathlib import Path
from sphere import triangulation

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")


@lru_cache(None)
def cost(d):
    return F(d-12,d)


def multisets(minimum,left,count):
    if count==0:
        yield ()
        return
    for degree in range(minimum,157):
        weight=cost(degree)
        if count*weight>=left:
            break
        for rest in multisets(degree,left-weight,count-1):
            yield (degree,)+rest


def weight_options(a):
    out=[set() for _ in range(12)]
    for mask in product((0,1),repeat=11):
        # One means high. All non-high positions are treated as low to
        # minimise charge. We forget the exact order after computing weights.
        w=[]
        for cycle in [mask[:a],mask[a:]]:
            for i,high in enumerate(cycle):
                if high:
                    j=(1-cycle[i-1])+(1-cycle[(i+1)%len(cycle)])
                    w.append(F(4-j,2))
        out[sum(mask)].add(tuple(sorted(w,reverse=True)))
    return out


def profiles():
    allsets=[list(multisets(13,F(1),i)) for i in range(12)]
    result=[]
    for a in (3,4,5):
        weight_lists=weight_options(a)
        accepted=[]
        for k,seqs in enumerate(allsets):
            # For fixed degrees and multipliers, the minimum pairs
            # largest multiplier with smallest cost (rearrangement).
            accepted.append([seq for seq in seqs if any(
                sum((c*cost(d) for c,d in zip(weights,seq)),F(0))<1
                for weights in weight_lists[k])])
        counts=list(map(len,accepted))
        assert counts==[1,144,371,358,282,187,57,8,0,0,0,0]
        print(f"Rims {a}+{11-a} : {sum(counts)} heavy degree multisets",counts)
        if result:
            assert result==accepted
        result=accepted
    independent=[[ds for ds in combinations_with_replacement(range(13,23),k)
                  if sum((F(d-12,d//2) for d in ds),F(0))<1] for k in range(6)]
    assert list(map(len,independent))==[1,10,15,9,4,2]
    print("Independent set variant:",sum(map(len,independent)),"multisets")
    stored={'general':result,'independent':independent}
    data=Path(__file__).with_name('profiles.json')
    assert json.loads(data.read_text())==json.loads(json.dumps(stored))


def example():
    data=json.loads(Path(__file__).with_name("example.json").read_text())
    P=triangulation(data["level"])
    n=len(P)
    f=data["permutation"]
    assert n==162 and sorted(f)==list(range(n))
    inverse={x:i for i,x in enumerate(f)}
    Q=[{inverse[y] for y in P[x]} for x in f]
    G=[p|q for p,q in zip(P,Q)]
    for T in (P,Q):
        assert sum(map(len,T))==6*n-12
        for x in range(n):
            assert x not in T[x] and all(x in T[y] for y in T[x])
    assert not any(p&q for p,q in zip(P,Q))
    assert sorted(map(len,G))==[11]*24+[12]*138
    edges=[(x,y) for x in range(n) for y in G[x] if x<y]
    assert len(edges)==960
    a,b=data["rings"]
    ring=a+b
    assert len(a)==5 and len(b)==6 and set(a)==P[0] and set(b)==Q[0]
    for cycle,T in [(a,P),(b,Q)]:
        for i,v in enumerate(cycle):
            assert len(G[v])==12
            assert G[v]&G[0]=={cycle[i-1],cycle[(i+1)%len(cycle)]}
            assert cycle[i-1] in T[v]
    def check(c,k,deleted=False):
        assert len(c)==n
        if deleted:
            assert c[0]==-1
        assert all(0<=j<k for j in c[int(deleted):])
        assert all(c[x]!=c[y] for x,y in edges)
    check(data['free'],7)
    C=data["locked"]
    check(C,11,True)
    assert [C[v] for v in ring]==list(range(11))
    allowed={}
    for cycle in [a,b]:
        for i,v in enumerate(cycle):
            allowed[v]=set(range(11))-{C[x] for x in G[v]-G[0]-{0}}
            assert allowed[v]=={C[v],C[cycle[(i+1)%len(cycle)]]}
    ok=0
    for val in product(*(sorted(allowed[v]) for v in ring)):
        c=C[:]
        for x,y in zip(ring,val):
            c[x]=y
        if all(c[x]!=c[y] for x,y in edges):
            ok+=1
            assert len(set(val))==11
    assert ok==4
    print(f"{n} vertices, {len(edges)} edges, two triangulations. Proper seven-colouring checked.")
    print(f"Fixed exterior: {ok} of 2048 ring assignments are proper, all rainbow.")
    assert 23 not in G[0] and 20 in G[0] and 23 in G[20]
    c=C[:]
    for x,old,new in [(23,8,7),(20,5,8),(0,-1,5)]:
        assert c[x]==old
        c[x]=new
        check(c,11,x!=0)
    print("Recolour 23 from 8 to 7, then 20 from 5 to 8, then colour 0 with 5. Verified.")


if __name__=="__main__":
    profiles()
    example()
