"""Standard-library replay: exact colour-copy and veto on A’s genuine leaf carriers."""
import json
from pathlib import Path
from itertools import combinations
from rotation import rotation,e
D=json.loads(Path(__file__).with_name('certificate.json').read_bytes())
def clique(a):return set(combinations(sorted(a),2))
def P(z):
    assert len(z['pages'])==len(z['rot'])==2
    F=[]
    for lst,r in zip(z['pages'],z['rot'],strict=True):
        assert len(r)==z['n']
        E=set(map(tuple,lst));assert len(E)==len(lst)
        rotation(r,E);F.append(E)
    assert not F[0]&F[1]
    return F
def word(w,n,E):
    assert len(w)==n and all(0<=h<9 for h in w) and all(w[a]!=w[b]for a,b in E)
def mask(w,F):return sum((w[a]==w[b])<<i for i,(a,b)in enumerate(F))

B=D['source'];B0=P(B);E=B0[0]|B0[1]
A=D['route'];G=P(A);H=G[0]|G[1]
assert B['n']==21 and len(E)==100 and A['n']==39 and len(H)==198
# Old K7 cannot use six hues. In each step a restriction to the old
# edge-deleted graph pins the repaired endpoints to the same colour.
# The new K6 cannot avoid that common colour at every one of its six nodes.
F=clique(range(7));used=set(range(7))
for u,v,L,R in B['source']['trace']:
    assert e(u,v)in F and set(L).isdisjoint(R) and used.isdisjoint(set(L)|set(R))
    assert len(L)+len(R)==6 and L and R
    F.remove(e(u,v))
    F|=clique(L+R)|{e(u,j)for j in L}|{e(v,j)for j in R}
    used.update(L+R)
assert used==set(range(19))
assert F|{(19,20)}|{e(a,b)for a in (19,20)for b in range(19)}==E
# Joining the two authorities requires a ninth colour.
M={int(a):b for a,b in A['map'].items()}
assert set(M)==set(range(21)) and len(set(M.values()))==21
assert set(M.values())&set(range(21))=={4,19,20}
assert A['added']==[[1,[13,36]]]
assert H==E|{e(M[u],M[v])for u,v in E}|{(13,36)}
word(B['word'],21,E);word(A['word'],39,H)
for X in D['boards']:
    n=X['n'];shape=X['source_size'];p,q=X['holders'];b=X['omit'];u=X['blocker']
    assert n==shape+2 and shape in (21,39) and (p,q)==(shape,shape+1)
    S,T=map(set,X['incidences']);V=set(X['leaf']);i=X['control_index'];F=X['flags']
    assert len(V)==6 and b in V and X['controls']==([[0,4],[9,11]]if shape==21 else A['controls'])
    assert u in F[i] and not set(F[i])&V
    K=E if shape==21 else H
    assert clique(V|{19,20})<=K
    assert all(any(e(a,v) in K for a in F[i])for v in V)
    assert len(S)==len(T)==4 and S.isdisjoint(T) and S|T==V-{b}|{19,20,u}
    Q=P(X);NE=Q[0]|Q[1]
    J={e(p,z)for z in S}|{e(q,z)for z in T}
    assert F==X['controls']+[[p,q],[p,b],[4,b]]
    assert i==1+i//2*2 and i<len(X['controls'])
    kill=X['kill']
    if kill:
        h,f=kill;assert tuple(f)==e(p,b) and tuple(f) in Q[h]
        J.add(tuple(f))
    assert not J&K and NE==K|J
    # The six leaf sites are a clique; they see both authorities and at
    # least one endpoint of the split comparison. If this comparison
    # agrees, their six colours, the two authorities and u exhaust the
    # palette. Equal probes jointly see eight of these colours, omitting
    # only b, so they take b's colour. The actual p--b edge vetoes this.
    j=len(X['controls'])
    allowed={m for m in range(1<<len(F)) if not (m>>i&1 and m>>j&1 and not(m>>(j+1)&1))
             and not (kill and m>>(j+1)&1)}
    W={int(m):w for m,w in X['words'].items()}
    assert set(W)==allowed
    for a,w in W.items():
        word(w,n,NE);assert mask(w,F)==a
    print(n,list(map(len,Q)),len(W),'exact modes', ['copy','veto'][bool(kill)])
assert len(D['boards'])==6
