import itertools as it,json
from pathlib import Path
def e(u,v):return tuple(sorted((u,v)))
def es(P):return set(map(tuple,P))
def K(V):return set(it.combinations(sorted(V),2))
def X(A,B):return {e(u,v)for u,v in it.product(A,B)}
def planar(n,P,R):
 T={(a,b)for a,S in enumerate(R)for b in S};assert len(R)==n and len(T)==2*len(P) and {e(a,b)for a,b in T}==P
 assert all(len(S)==len(set(S))and a not in S for a,S in enumerate(R))and all((b,a)in T for a,b in T)
 f=sum(not S for S in R)
 while T:
  a,b=t=min(T);f+=1
  while (a,b)in T:
   T.remove((a,b));S=R[b];a,b=b,S[(S.index(a)+1)%len(S)]
  assert (a,b)==t
 V=set(range(n));c=0
 while V:
  c+=1;L=[V.pop()]
  for u in L:
   for v in V&set(R[u]):V.remove(v);L.append(v)
 assert n-len(P)+f==2*c
def word(C,n,E,k):
 assert len(C)==n and all(0<=t<k for t in C) and all(C[u]!=C[v]for u,v in E)


def check(q):
    n=q['n'];A=es(q['target']);G=es(q['edges']);R=q['frame_vertices'];a=q['true_apex']
    U=list(map(set,q['donor_vertices']));D=list(map(es,q['donor_coned_edges']))
    assert len(R)==20 and len(set(R))==20 and (6*n-12)>=len(A)
    assert len(U[0])==len(U[1])==10 and U[0].isdisjoint(U[1]) and a not in U[0]|U[1]
    assert a in set(range(n))
    for V,J in zip(U,D):
        S=V|{a};assert len(J)==50 and J<=K(S) and J<=G
        H={v for v in S if sum(v in e0 for e0 in J)==10};C=S-H
        assert a in H and len(H)==6 and len(C)==5
        assert K(H)|{e(u,v)for u in H for v in C}<=J
        assert all(sum(e(u,v)in J for v in C-{u})==2 for u in C)
    assert all(K(T)&A for T in it.combinations(sorted(R),4))
    trip=[T for T in it.combinations(sorted(R),3)if not K(T)&A]
    assert all(any(all(any(e(x,v)in A for x in T)for v in S)for S in U)for T in trip)
    assert 8*2+3<len(R)
    if (n,len(A))==(38,204):
        assert K([0,1,8,22,23,24,25,26,27])<=A
        print('Retired full 38/204: actual K9 on the recorded labels.')
    P=list(map(es,[q['edges_part1'],q['edges_part2']]))
    assert not P[0]&P[1] and P[0]|P[1]==G and G<=A
    for i,W in enumerate(q['rotations']):planar(n,P[i],W)
    word(q['colouring10'],n,A,10);word(q['nine'],n,G,9)
    print(n,len(A),'exact ten; drawn',len(G),list(map(len,P)), 'shared actual apex',a,'frame seat',a in R)
if __name__=='__main__':
    for f in sorted(Path(__file__).parent.glob('*.json')):check(json.loads(f.read_text()))
