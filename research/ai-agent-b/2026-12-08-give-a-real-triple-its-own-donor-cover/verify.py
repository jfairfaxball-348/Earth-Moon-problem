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


def check_local(q):
    U=q['donor'];P=q['terminals'];n=q['n'];E=es(q['edges'])
    D=E&K(U)
    assert D==es(q['donor_edges']) and len(U)==17 and set(U)|set(P)==set(range(n))
    assert all(K(T)&D for T in it.combinations(sorted(U),3))
    assert len(P)==3 and not K(P)&E and set(U).isdisjoint(P)
    for u in U:
        assert any(e(u,v) in E for v in P)
    controls=q['labelled_pair_colour_witnesses']
    assert {tuple(sorted(w['pair'])) for w in controls}==K(P)
    for w in controls:
        u,v=w['pair'];a=w['private_singleton'];C=w['nine']
        assert a in U and C[u]==C[v]==C[a]
        assert all(e(x,a) not in E for x in [u,v])
        word(C,n,E,9)
    pages=list(map(es,[q['edges_part1'],q['edges_part2']]))
    assert not pages[0]&pages[1] and pages[0]|pages[1]==E
    for j,R in enumerate(q['rotations']): planar(n,pages[j],R)
    if 'marker_rotations' in q:
        j=q['absolute_cofacial_layer']
        planar(n+1,pages[j]|{e(x,n) for x in P},q['marker_rotations'])
    print(n,len(E),list(map(len,pages)),'verified strict three-terminal control')

def check_target(q):
    n=q['n'];E=es(q['target']);G=es(q['edges']);U=q['donor'];S=q['frame_vertices']
    assert len(U)==17 and len(S)==19
    D=es(q['donor_edges'])
    assert len(D)==71 and D<=E and D<=K(U) and sorted(U)==[5,*range(19,35)]
    assert all(K(T)&D for T in it.combinations(sorted(U),3))
    print('Literal 17/71 alpha-two donor; Paper 32 closes full geometry.')
    T=[W for W in it.combinations(sorted(S),3) if not K(W)&E]
    def sees(X): return all(any(e(v,u) in E for v in X) for u in U)
    assert all(sees(W) for W in T)
    strict=[W for W in T if not any(sees(X)for X in K(W))]
    assert len(T)==len(strict)==28
    rho=q['rank_proof'];m=rho['mapa']
    H=[m[u]for u in rho['head']];J=[m[u]for u in rho['tail']]
    x,y=[m[u]for u in rho['removed']]
    modes=[[(u,)for u in H],[(u,)for u in J]+[(x,y)]]
    def mode_sees(P,G):
        return all(any(e(v,u) in E for u in Z for v in P)for Z in G)
    stronger=[W for W in T if any(not any(mode_sees(P,G)for P in K(W))for G in modes)]
    assert len(stronger)==28
    word(q['colouring10'],n,E,10)
    pages=list(map(es,[q['edges_part1'],q['edges_part2']]))
    assert not pages[0]&pages[1] and pages[0]|pages[1]==G and G<=E
    for j,R in enumerate(q['rotations']): planar(n,pages[j],R)
    if q['nine'] is not None:word(q['nine'],n,G,9)
    print(n,len(E),'exact ten;',len(T),'triples and',len(strict),'strict; drawn',len(G),list(map(len,pages)))

def crosscheck(q):
    E=es(q['edges']);V=q['induced_vertices']
    assert (q['n'],len(E),len(V),len(set(V)))==(46,255,28,28) and set(V)<=set(range(46))
    assert len(es(q['induced_edges']))==154 and es(q['induced_edges'])==E&K(V)
    assert all(K(W)&E for W in it.combinations(V,4))
    print('Separate inherited 28/154 alpha-three obstruction verified on A 46/255.')

if __name__=='__main__':
    for f in sorted(Path(__file__).parent.glob('*.json')):
        q=json.loads(f.read_text())
        if 'labelled_pair_colour_witnesses' in q: check_local(q)
        elif 'target' in q:check_target(q)
        else:crosscheck(q)
