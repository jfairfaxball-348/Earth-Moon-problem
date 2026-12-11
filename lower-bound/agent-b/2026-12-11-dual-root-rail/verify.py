"""Replay the finite hypotheses and chromatic consequences of the dual-root rail lemma."""
import itertools as I
import json
from pathlib import Path
from rotation_replay import edge as E,verify_pages
def word(F,w,n):
    assert len(w)==n and all(w[a]!=w[b]for a,b in F)
def main():
    D=json.loads(Path(__file__).with_name('certificate.json').read_text())
    T=D['target'];a,b,x,u=5,9,0,12;n=12
    B={tuple(e)for e in T['arm']}
    V=set(range(13))-{11}; U=V-{u}
    assert len(V)==12 and len(B)==58 and {e for e in B if u in e}=={E(u,i)for i in U-{a,b}}
    assert E(a,b) in B and E(a,x) not in B and E(b,x) in B
    Bplus=B|{E(a,x)}; F={e for e in Bplus if u not in e}
    K={v for v in U if all(E(v,z)in F for z in U-{v})}
    R=U-K
    assert len(K)==6 and len(R)==5
    assert all(sum(E(v,z) in F for z in R-{v})==2 for v in R)
    for t,w in zip((a,b),D['pinned_inactive_words']):
        word(Bplus,w,13);assert set(w)==set(range(9)) and w[u]==w[t]
        assert len({w[a],w[b],w[x]})==3
    M=[{int(k):v for k,v in d.items()}for d in T['maps']]
    assert len(M)==7 and set.union(*(set(m.values())for m in M))==set(range(72))
    assert all(set(m)==V and (m[a],m[b])==(0,1)for m in M)
    assert all(set(i.values())&set(j.values())=={0,1}for i,j in I.combinations(M,2))
    G,H=map(lambda e:{tuple(p) for p in e},(T['outlet'],T['shadow']))
    c=T['centre'];assert len(G)==10 and len(H)==3
    J={E(m[i],m[j])for m in M for i,j in B}|{E(0,M[c][x])}
    J|={E(M[i][u],M[j][u])for i,j in G}|{E(M[i][x],M[j][x])for i,j in H}
    assert len(J)==414 and J=={tuple(e)for e in T['edges']}
    word(J,T['word10'],72);assert set(T['word10'])==set(range(10))
    def ok(w,G,H,pin):
        return (not pin or w[c]!=2) and all(w[i]!=w[j] or w[i]==2 for i,j in G) and all(w[i]!=2 or w[j]!=2 for i,j in H)
    assert not any(ok(w,G,H,True)for w in I.product(range(3),repeat=7))
    for typ,e,w in T['releases']:
        assert ok(w,G-({tuple(e)}if typ=='outlet'else set()),H-({tuple(e)}if typ=='shadow'else set()),typ!='root')
    assert any(c in e for e in G) # pin obstruction; also G is not a matching
    print('verified arm hypotheses and exact-ten 72/414; the dual-root lemma excludes a biplanar split')
    d=D['moving'];F=verify_pages(d);p={tuple(e)for e in d['pages'][1]};r=(0,51)
    assert r in p and len(F)==273 and d['n']==52
    for mode,w in zip((0,1),d['word9_by_first_swap']):
        word(F,w,52);assert set(w)==set(range(9)) and (w[0]!=w[50])==bool(mode)
    word(F-{r},d['equal_word'],52);assert d['equal_word'][0]==d['equal_word'][51]
    print('verified 52/273 with held comparison; copy and swap still extend to nine')
if __name__=='__main__':main()
