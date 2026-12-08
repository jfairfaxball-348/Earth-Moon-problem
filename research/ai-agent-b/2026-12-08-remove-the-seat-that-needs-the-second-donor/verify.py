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


def donor(q):
    s=q['steps']
    X=set.union(*map(es,s['base1']))
    Y=set.union(*map(es,s['base2']))
    assert X==Y==K(range(8))
    a,b=s['identified']
    old=tuple(s['old_deleted'])
    new=tuple(s['new_deleted'])
    assert a in old and b in new
    m={int(w):v for w,v in s['new_map'].items()}
    assert len(m)==len(set(m.values()))==8 and m[b]==a and set(m.values())-{a}==set(range(8,15))
    j=e(sum(old)-a,m[sum(new)-b])
    assert j==tuple(s['join'])
    D=(X-{old})|{e(m[x],m[y])for x,y in Y-{new}}|{j}
    assert len(D)==55
    P=list(map(es,q['native_local_pages']))
    assert not P[0]&P[1] and P[0]|P[1]==D
    for i,T in enumerate(q['native_local_rotations']):planar(15,P[i],T)
    f=q['mapping']
    assert len(f)==len(set(f))==15
    assert es(q['edges'])=={e(f[x],f[y])for x,y in D}
    return set(f),es(q['edges'])


def check(q):
    n=q['n'];A=es(q['target']);E=es(q['edges']);R=q['frame_vertices'];U=q['donor_vertices'];J=es(q['donor_edges'])
    c=q.get('known_sparse_17_core')
    if c:
        V=c['vertices'];D=es(c['edges'])
        assert len(V)==len(set(V))==17 and len(D)<76 and D<=A and D<=K(V)
        assert all(D&K(T) for T in it.combinations(V,3))
        print('Retired full geometry by literal sparse alpha-two 17-core:',len(D))
    assert len(R)==len(set(R))==20 and len(U)==len(set(U))==15
    assert set(R)|set(U)==set(range(n)) and J<=A and J<=K(U)
    if q.get('rank_proof'):
        V,D=donor(q['rank_proof']);assert V==set(U) and D==J
    else:
        assert all(K(X)&J for X in it.combinations(U,3))
    assert all(K(X)&A for X in it.combinations(R,4))
    tri=[X for X in it.combinations(R,3)if not K(X)&A]
    assert len(tri)==74
    assert all(all(any(e(x,u)in A for x in X)for u in U)for X in tri)
    assert 8*2+3<len(R)
    P=list(map(es,[q['edges_part1'],q['edges_part2']]))
    assert not P[0]&P[1] and P[0]|P[1]==E and E<=A
    for i,W in enumerate(q['rotations']):planar(n,P[i],W)
    word(q['colouring10'],n,A,10);word(q['nine'],n,E,9)
    print(n,len(A),len(E),list(map(len,P)),'verified: one rank-eight donor, 74 actual three-way covers')
if __name__=='__main__':
    for f in sorted(Path(__file__).parent.glob('*.json')):
        check(json.loads(f.read_text()))
