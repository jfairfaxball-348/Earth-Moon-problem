"""Exact finite check on the full-page assignments of nine complete contacts to a low P4."""
from itertools import combinations
T=((0,1),(1,2),(2,3))
PAGE0=(7,3,5)  # all, two adjacent, two separated
V=set(range(4))
TRIPLES=[sum(1<<u for u in U)for U in combinations(range(4),3)]
CYCLIC=[{3,6,12,9},{3,10,12,5},{5,6,10,9}]

def parts(E):
    C=[{i}for i in range(4)]
    for a,b in E:
        X=C[a]|C[b]
        for c in X:C[c]=X
    return C

def check(f0,triangle):
    P=[{e for j,e in enumerate(T)if (f0>>j&1)==1-i}for i in (0,1)]
    N=[parts(q)for q in P]
    R=[(m,15^m)for m in range(16)]
    H=[]
    for r in R:
        H.append([sum(1<<x for x in {min(N[i][a])for a in range(4)if p>>a&1})for i,p in enumerate(r)])
    F=[[all(u&v for u,v in zip(a,b))for b in H]for a in H]
    cycles=[{k for k,Q in enumerate(CYCLIC)if {sum(1<<u for u in e)for e in p}<=Q}for p in P]
    chosen=[]
    pure=[0,0]; triples=[[0]*4 for _ in P]; area=[0,0]
    complete=0; calls=0
    def rec(st,cost):
        nonlocal calls,complete
        calls+=1
        if len(chosen)==9:
            complete+=1
            assert False, (f0,triangle,chosen)
        for m in range(st,16):
            R0=R[m]
            D=max(0,R0[0].bit_count()-2),max(0,R0[1].bit_count()-2)
            T0=[[a for a,t in enumerate(TRIPLES)if t&R0[i]==t]for i in (0,1)]
            if any(area[i]+D[i]>4 or any(triples[i][a]>=2 for a in T0[i])for i in (0,1)):continue
            q=R0.index(15) if 15 in R0 else -1
            if q>=0 and pure[q]>=2:continue
            near=[v for v in chosen if F[m][v]]
            if triangle:
                if any(F[a][b]for a,b in combinations(near,2)):continue
            elif cost+len(near)>3:continue
            if q>=0:pure[q]+=1
            chosen.append(m)
            for i in (0,1):
                area[i]+=D[i]
                for a in T0[i]:triples[i][a]+=1
            viable=True
            for i in range(2):
                if pure[i]!=2:continue
                M=[R[v][i]for v in chosen if R[v][i]!=15]
                if any(x.bit_count()>2 for x in M):
                    viable=False;break
                Q={x for x in M if x.bit_count()==2}
                if not any(Q<=CYCLIC[u]for u in cycles[i]):
                    viable=False;break
            if viable:rec(m,cost+len(near))
            for i in (0,1):
                area[i]-=D[i]
                for a in T0[i]:triples[i][a]-=1
            chosen.pop()
            if q>=0:pure[q]-=1
    rec(0,0)
    return calls,complete

if __name__=='__main__':
    for p in PAGE0:
        print(p,check(p,False),check(p,True),flush=True)
