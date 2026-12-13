"""Check the two port exports, genuine weld, and ordinary-nine modal table."""
import json
from pathlib import Path
from itertools import combinations,product
from rotation_replay import edge,verify_pages

def clique(U):return set(combinations(sorted(U),2))
def join(U,V):return {edge(u,v)for u,v in product(U,V)}
def oriented_face(p,R):
    u,v=p;seen=[]
    while not seen or (u,v)!=p:
        seen.append((u,v));u,v=v,R[v][(R[v].index(u)-1)%len(R[v])]
    return seen
def proper(F,w,n):
    assert len(w)==n and all(0<=c<9 for c in w) and all(w[u]!=w[v]for u,v in F)
for d in json.loads(Path(__file__).with_name('certificate.json').read_text()):
    Q=d['sources'];assert len(Q)==2
    p0,p1=map(verify_pages,Q)
    R=list(range(4,9))
    J=clique(range(4))|join(range(4),R)|{edge(u,v)for u,v in zip(R,R[1:]+R[:1])}
    # K4 joined to a pentagon needs exactly 7 colours.
    assert len(J)==31
    for i,H in enumerate(Q):
        U=([p0,p1][i]);F=U[0]|U[1]
        miss={edge(0,[11,9][i]),edge(4,[11,9][i])}
        assert F==(J|join(range(9),[9,10,11])|{(9,10)})-miss
        assert [len(T)for T in U]==[28,29]
        add0={(9,11),(10,11),(9,12),(10,12),(11,12)}
        add1={(9,10)}
        assert H['augmented']==[list(map(list,sorted(add0))),list(map(list,sorted(add1)))]
        for z,S in enumerate([add0,add1]):
            A=U[z]|S;n=13 if z==0 else 12
            W=H['augmented_rot'][z]
            verify_pages(dict(n=n,pages=[sorted(A),[]],rot=[W,[[]for _ in range(n)]]))
            assert len(A)==3*n-6
            if z==0:
                assert set(W[12])=={9,10,11}
                assert all(len(oriented_face((12,v),W))==3 for v in W[12])
    P=verify_pages(d);F=P[0]|P[1]
    assert d['n']==22 and len(F)==114
    M={int(u):v for u,v in d['map'].items()}
    assert M=={**{i:i+12 for i in range(9)},9:9,10:10,11:21}
    for i in (0,1):
        f=p0[i]|{edge(M[u],M[v])for u,v in p1[i]}|({(11,21)}if i==0 else set())
        assert P[i]==f
    assert tuple(d['hold'])==(11,21)
    def mode(w):
        # First output misses only hub 0 and rim 4. Two reference hues
        # lie outside its rank-seven old body; there are no other escapes.
        A=[9,10,0,4];assert len({w[u]for u in A})==4
        assert w[11] in {w[u]for u in A}
        i=next(i for i,u in enumerate(A)if w[11]==w[u])
        j=0 if w[21]==w[9] else 1 if w[21]==w[10] else 2
        k=1 if w[9]==w[12] else 2 if w[9]==w[16] else 0
        # In the other scope, an output outside the refs makes the shell
        # avoid its hue and ref 10, so it consumes the remaining seven.
        # Ref 9 must then occur exactly in one of its two nonadjacent-to-ref
        # slots, which are adjacent to each other. If output=ref 9, its
        # complete shell contacts forbid either slot from carrying ref 9.
        assert not(j==0 and k or j==2 and k==0)
        return f'{i}{j}{k}'
    expected={f'{i}{j}{k}'for i in range(4)for j,k in [(0,0),(1,0),(1,1),(1,2),(2,1),(2,2)]
              if not(i==0 and j==0 or i==1 and j==1)}
    assert len(expected)==20 and set(d['words'])==expected
    for m,w in d['words'].items():
        proper(F,w,22);assert mode(w)==m
    proper(F-{(11,21)},d['before'],22);assert mode(d['before'])=='000'
    proper(F,d['word9'],22)
    print('12/57 + 12/57: checked export pockets, actual 22/114 comparison, all 20 ordinary-nine modes')
