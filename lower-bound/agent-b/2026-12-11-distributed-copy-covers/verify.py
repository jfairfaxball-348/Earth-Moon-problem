"""Verify opposite colour-cover sources and the six-name chart independently."""
import itertools as I,json
from pathlib import Path
from rotation_replay import edge as E,verify_pages
D=Path(__file__).resolve().parent
def proper(w,F,n):
    return len(w)==n and min(w)>=0 and max(w)<9 and all(w[u]!=w[v]for u,v in F)
def clique(S):
    return {E(u,v)for u,v in I.combinations(S,2)}
def six():
    z=json.loads((D/'six.json').read_text());F=verify_pages(z)
    d=z['original'];O=verify_pages(d);a,b=z['groups']
    u=16;assert F==O|{E(u,v)for v in a+b if v!=u}
    assert len(a)==len(b)==3 and clique(a)|clique(b)<=F and len(F)==86 and z['n']==17
    V=set(range(11));Q=O&clique(V)
    C={v for v in V if all(E(u,v) in Q for u in V-{v})};R=V-C
    assert len(C)==6 and len(R)==5 and all(sum(E(u,v)in Q for u in R-{v})==2 for v in R)
    for x,y in I.product(a,b):
        if E(x,y) not in F:
            assert all(E(x,v)in F or E(y,v)in F for v in V)
    assert proper(z['word9'],F,17)
    print('17/86, two real three-cliques carry six distinct hues in every proper nine-word.')
def copies():
    z=json.loads((D/'opposite.json').read_text());T=verify_pages(z);d=z['old'];F=verify_pages(d)
    M=z['branches'];assert len(M)==2 and set(M[0])&set(M[1])=={0}and [f[2]for f in M]==[0,0]
    S=[0,1,2,3,11,12,13,14];assert clique(S)<=F
    A={i:{v if u==i else u for u,v in F if i in (u,v)}for i in range(15)}
    def exact(D):
        if len(D)==15:
            assert D[2]in {D[4],D[10]}
            return 1
        C,k=min([(set(range(9))-{D[t]for t in A[i]if t in D},i)for i in range(15)if i not in D],key=lambda z:(len(z[0]),z[1]))
        return sum(exact({**D,k:c})for c in C)
    assert exact(dict(zip(S,range(8))))==48
    P=[set(map(tuple,p))for p in d['pages']];U=[set(map(tuple,p))for p in z['pages']]
    for j in (0,1):
        assert U[j]=={E(f[u],f[v])for k,f in enumerate(M)for u,v in P[j^k]}
    assert len(T)==156 and z['n']==29 and proper(z['word9'],T,29)
    print('29/156: two distinct covers of one true hue, their actual edges on opposite pages.')
if __name__=='__main__':six();copies()
