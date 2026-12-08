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

if __name__=='__main__':
    q=json.loads(Path(__file__).with_name('three-ports-24-120.json').read_text())
    n=q['n'];E=es(q['edges']);U=q['donor'];F=q['terminals'];P=list(map(es,[q['edges_part1'],q['edges_part2']]))
    assert (n,len(E))==(24,120) and not P[0]&P[1] and E==P[0]|P[1]
    assert len(F)==3 and F==[21,22,23] and not K(F)&E
    k,D=hajos(q['donor_proof'])
    assert k==21 and U==list(range(k)) and len(D)==99 and D==es(q['donor_edges'])==E&K(U)
    L=[{u for u in U if e(u,v)in E}for v in F]
    assert list(map(len,L))==[7,7,7] and set.union(*L)==set(U) and sum(map(len,L))==len(U)
    for j,T in enumerate(q['rotations']):planar(n,P[j],T)
    B=q['pair_colour_witnesses']
    assert {tuple(s['ports'])for s in B}==K(F)
    for s in B:
        x,y=s['ports'];w=s['nine'];word(w,n,E,9);assert w[x]==w[y]
    print('Strict three-port cover: 21 donor vertices in disjoint 7+7+7 neighbourhoods, pages',list(map(len,P)))
