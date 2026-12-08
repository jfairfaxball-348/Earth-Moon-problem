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


def check_base(P):
    E=set.union(*map(es,P))
    H={v for v in range(11)if sum(v in f for f in E)==10}
    C=set(range(11))-H
    assert len(H)==6 and len(C)==5
    assert len(E)==50 and K(H)|{e(v,u)for v in H for u in C}<=E
    cyc={u:{v for v in C if e(u,v)in E}for u in C}
    assert all(len(A)==2 for A in cyc.values())
    # A finite simple 2-regular graph on five vertices is a five-cycle.

def hajos(Q):
    check_base(Q['base_pages']);D=set.union(*map(es,Q['base_pages']));n=11
    for t in Q['hajos_steps']:
        F=t['fresh_pages'];check_base(F);E=set.union(*map(es,F));u,v=t['fresh_ends'];x,y=t['old_ends'];m=t['fresh_map']
        assert e(x,y) in D and e(u,v) in E and m[u]==x and len(set(m))==11 and set(m)-{x}==set(range(n,n+10))
        j=e(y,m[v]);assert j==tuple(t['join'])
        D=(D-{e(x,y)})|{e(m[a],m[b])for a,b in E-{e(u,v)}}|{j};n+=10
    return n,D


def check(q):
    A=es(q['target']);E=es(q['edges']);n=q['n'];U,V=map(set,q['donor_vertices']);R=sorted(q['frame_vertices'])
    assert len(R)==20 and len(U)==15 and not U&V and not V&set(R)
    L=es(q['old_donors'][0]['edges'])
    assert len(L)==60 and L<=A and L<=K(U) and all(K(T)&L for T in it.combinations(sorted(U),3))
    # A 15-label alpha-two body requires at least eight colours.
    D=es(q['third_donor_edges']);assert D<=E and D<=K(V)
    R0=q['third_donor_proof']
    if R0.get('type')=='independence_two_on_seventeen_actual_labels':
        assert len(V)==17 and len(D)==82 and all(K(T)&D for T in it.combinations(sorted(V),3))
    else:
        k,J=hajos(R0);m={int(u):v for u,v in q['third_donor_map'].items()}
        assert k==len(V)==21 and {m[u]for u in range(k)}==V
        assert {e(m[u],m[v])for u,v in J}==D
    assert all(K(T)&A for T in it.combinations(R,4))
    tri=[X for X in it.combinations(R,3)if not K(X)&A]
    def seen(X,W):return all(any(e(u,v)in A for u in X)for v in W)
    lost=[W for W in tri if not seen(W,U)]
    assert lost==[tuple(q['third_body_required_on'])]
    assert seen(lost[0],V)
    # Eight ordinary hues occupy <=2 frame seats; the one possible missing
    # rank-eight hue occupies <=3. The rank-nine body leaves no extra reserve.
    assert 8*2+3<len(R)
    P=list(map(es,[q['edges_part1'],q['edges_part2']]))
    assert not P[0]&P[1] and P[0]|P[1]==E and E<=A
    for j,X in enumerate(q['rotations']):planar(n,P[j],X)
    word(q['nine'],n,E,9);word(q['colouring10'],n,A,10)
    print(n,len(A),'exact ten; drawn',len(E),list(map(len,P)),'one essential port triple',lost[0])

if __name__=='__main__':
    for f in sorted(Path(__file__).parent.glob('*.json')):
        check(json.loads(f.read_text()))
