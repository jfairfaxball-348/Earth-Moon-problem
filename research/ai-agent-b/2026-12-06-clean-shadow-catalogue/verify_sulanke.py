"""Check all independent local share groups on each Sulanke deletion orbit."""
import itertools as it

V=set(range(11))
U=set(range(6))
R=set(range(6,11))
rim={tuple(sorted((6+j,6+(j+1)%5))) for j in range(5)}
E=set(it.combinations(sorted(U),2))|set(it.product(sorted(U),sorted(R)))|rim
assert len(E)==50
def check(e):
    H=E-{e};S=[]
    A={u:{v for v in V if v!=u and tuple(sorted((u,v))) in H} for u in V}
    out=[]
    for i in range(1,12):
       for L in it.combinations(sorted(V),i):
          if any(x in H for x in it.combinations(L,2)):continue
          N=set().union(*(A[v] for v in L))
          rho=len(N)-len(L)-5
          assert rho>=0
          S.append((L,rho))
          if rho==0:out.append(L)
    K=[W for W in it.combinations(sorted(V),8) if all(e in H for e in it.combinations(W,2))]
    return len(S),out,len(K)
assert check((0,1))==(17,[],0)
assert check((0,6))==(17,[],3)
assert check((6,7))==(18,[(6,7,9)],4)
print('universal/universal, universal/rim, rim/rim:',[check(e) for e in ((0,1),(0,6),(6,7))])
