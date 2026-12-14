"""Finite checks for the moving-hole note. Python 3.9 or later."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import json
from family import pack, square
from moves import (triangulation, relabel, union, opposing, proper,
                   inspect, bounded13, slides)

if not __debug__:
    raise RuntimeError("Run without -O.")


def check_paths():
    # A bit on an edge indicates a full exchange. d[i] is a bit mask
    # of the incident directed omissions assigned on edge i. A 1-bit at
    # the left endpoint and 2-bit at the right endpoint are allowed.
    # Dynamic programming minimises the omission count subject only
    # to the necessary local rules from the note.
    def minimum(full,cyclic,constrained=True):
        n=len(full)
        def options(i):
            if full[i]:
                return [0]
            left=full[i-1] if cyclic or i>0 else 0
            right=full[(i+1)%n] if cyclic or i+1<n else 0
            return [x for x in (1,2,3) if (not left or x&2) and (not right or x&1)]
        ans=1000
        for first in options(0):
            old={first:(first>0)+(first==3)}
            for i in range(1,n):
                new={}
                for now in options(i):
                    for prev,value in old.items():
                        if constrained and prev&2 and now&1:
                            continue
                        new[now]=min(new.get(now,1000),value+(now>0)+(now==3))
                old=new
            for last,v in old.items():
                if constrained and cyclic and last&2 and first&1:
                    continue
                ans=min(ans,v)
        return ans
    count=0
    for cyclic in [False,True]:
        for length in range(4 if cyclic else 1,14):
            best=1000
            for f in product([0,1],repeat=length):
                if any(a*b for a,b in zip(f,f[1:])) or (cyclic and f[-1] and f[0]):
                    continue
                count+=1
                value=minimum(f,cyclic)
                assert value>=length-(not cyclic),(cyclic,length,f,value)
                best=min(value,best)
            assert best==length-(not cyclic)
    print("Checked the path and cycle bounds on",count,"exchange patterns.")


def algebra():
    # The ordinary extension theorem, all possible budgets per vertex.
    for d in [11,12]:
        for a in range(d+1):
            for c in range(d-a+1):
                mu=(11 if d==11 else 2)-3*a-c
                if mu<0 and (mu!=-1 or d!=12):
                    continue
                for missing in range(d-11+1):
                    b=0 if d-missing==11 else 2
                    score=d-3*(a+missing)-5*b-c
                    scaled=6*score
                    if mu>=2:scaled-=d
                    if mu==-1:scaled+=8-missing-b
                    assert scaled>=0
                    if missing or (d==11 and mu>=2):
                        assert scaled>0
    for d in [11,12,13]:
        for missing in range(d-11+1):
            bmax=2*(d-missing-11)
            for h in range(d+1):
                if d==13:
                    if h<=1:
                        assert d-missing-bmax-h-2*bmax>=int(missing>0)
                    continue
                for c in range(h,d+1):
                    if c+h<=(10 if d==11 else 2):
                        assert d-3*missing-5*bmax-c-h>=int(d==11 or missing>0)
    for d in (11,12,13):
        for missing in range(d-10):
            for b in range(2*(d-11-missing)+1):
                for c in range(1+int(d==12)):
                    lower=(2*(d-3*(missing+b)-c)+2)//3-2*b
                    gain={11:-7,12:0,13:11-missing-b}[d]
                    assert gain+lower>=int(d==11 or missing>0)
    print("Degree, transfer, and partial-colouring inequalities passed.")


def load_case(name):
    D=json.loads(Path(__file__).with_name(name+'.json').read_text())
    P=triangulation(D['level'])
    Q=relabel(P,D['permutation'])
    before=union(P,Q)
    # Each initial layer edge has exactly its two incident facial
    # opposites as common neighbours. Vertex-disjoint flips preserve
    # each other's two faces. Each inserted diagonal was absent.
    opposing(P,Q)
    used=set()
    for w,i,x,y,z in D.get('flips',[]):
        assert i in (0,1) and len({w,x,y,z})==4
        assert used.isdisjoint({w,x,y,z})
        used.update([w,x,y,z])
        T=(P,Q)[i]
        assert y in T[x] and T[x]&T[y]=={w,z} and z not in before[w]
        T[x].remove(y);T[y].remove(x);T[z].add(w);T[w].add(z)
    return P,Q,D


def check_example(name):
    P,Q,data=load_case(name)
    G=union(P,Q)
    opp=opposing(P,Q)
    n=len(G)
    assert sum(map(len,G))==12*n-24
    assert min(map(len,G))==11
    a,b=data["rings"]
    S=a+b
    assert set(a)==P[0] and len(a)==5 and set(b)==Q[0] and len(b)==6
    locked=data['locked']
    assert locked[0]==-1 and all(0<=x<11 for x in locked[1:]) and proper(G,locked)
    assert proper(G,data['free']) and all(0<=x<7 for x in data['free'])
    assert [locked[v] for v in S]==list(range(11))
    outer=set()
    lists=[]
    for cycle,T in [(a,P),(b,Q)]:
        for i,x in enumerate(cycle):
            assert len(G[x])==12
            y=cycle[(i+1)%len(cycle)]
            assert y in T[x] and G[x]&G[0]=={y,cycle[i-1]}
            neighbours=G[x]-G[0]-{0}
            outer.update(neighbours)
            available=set(range(11))-{locked[j] for j in neighbours}
            assert available=={locked[x],locked[y]}
            lists.append(sorted(available))
    count=0
    for assignment in product(*lists):
        c=locked[:]
        for x,y in zip(S,assignment):
            c[x]=y
        if all(c[x]!=c[y] for x in S for y in G[x]):
            count+=1
            assert len(set(assignment))==11
    assert count==4
    path,x,fill,result=slides(G,locked)
    assert len(set(result[i] for i in S))<=10
    profile=Counter(map(len,G))
    if name=='example':
        assert profile=={11:24,12:138}
        hist,bad=inspect(G,opp,[])
        assert not bad and bounded13(G,opp)
        assert hist=={0:5,1:33,2:100,9:1,10:7,11:16}
        assert (path,x,fill)==([20,23],23,5)
    else:
        assert len(data['flips'])==84 and profile=={11:189,12:288,13:165}
        assert len(outer)==84 and all(len(G[x])==13 for x in outer)
        assert not bounded13(G,opp)
        assert (path,x,fill)==([101,42],42,7)
        changed=[u for u in range(n) if len(G[u])==13 and result[u]!=locked[u]]
        assert changed==[42]
    print(f"{n} vertices, {6*n-12} edges, degree counts",dict(sorted(profile.items())))
    print(f"  {count} of 2048 assignments proper, all rainbow. Whole graph seven-colouring verified.")
    print("  Slide the hole along",[0]+path,"then fill with",fill)


def check_family(m):
    P,Q,f,_=pack(m)
    Q=relabel(Q,f)
    G=union(P,Q)
    assert f[:2]==[22,82] and not (square(Q)[0]&G[1])
    assert all(not (x&y) for x,y in zip(square(P),square(Q)))
    opp=opposing(P,Q)
    assert [len(G[i]) for i in (0,1)]==[m+6,m+6]
    hist,bad=inspect(G,opp,[0,1])
    assert not bad
    assert all(z not in G[y] for pairs in opp for y,z in pairs.values())
    print(f"{len(G)} vertices, two hubs of degree {m+6}, exterior-extension test passed.")


if __name__=='__main__':
    check_paths()
    algebra()
    for name in ('example','blocked'):
        check_example(name)
    for m in (8,16,32):
        check_family(m)
    from share import flipped,obstruction
    P,Q,_=load_case('example')
    flipped(P,Q)
    P,Q,_=load_case('blocked')
    obstruction(P,Q)
