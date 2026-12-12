"""Literal replay of the same-right double and triple colour choices."""
from itertools import combinations
from pathlib import Path
import json
from rotation import sheet,sulanke
P=Path(__file__).parent
def e(a,b):return tuple(sorted((a,b)))
def es(x):return set(map(tuple,x))
def load(f):return json.loads((P/f).read_text())
def pages(d):
    assert len(d['pages'])==len(d['rot'])==2
    n=d['n'];Q=[es(x)for x in d['pages']]
    assert not Q[0]&Q[1] and all(0<=u<v<n for G in Q for u,v in G)
    assert all(len(a)==len(b)for a,b in zip(Q,d['pages']))
    for F,R in zip(Q,d['rot']):sheet(n,F,R)
    return Q[0]|Q[1]
def normalize(d):
    M={v:int(k)for k,v in d['projection_right'].items()};assert set(M.values())==set(range(18))
    for u in range(29):
        if u not in M:M[u]=len(M)
    E0=set.union(*map(es,d['pages']))
    g,=d['missing_actual'];p,q=map(M.get,g)
    C={M[v]for u,v in ((int(k),v)for k,v in d['projection_left'].items())if u not in (0,1)}
    assert len(C)==11
    J={u:i for i,u in enumerate(sorted(C))}
    E={e(M[u],M[v])for u,v in E0}
    sulanke({e(J[u],J[v])for u,v in E if u in C and v in C})
    assert M[0]==p and p>=18 and q<18 and e(p,q) not in E 
    return E,p,q,C
def map_arm(T,i):
    E,x,y,C=T
    f=lambda v:v if v<18 else v+11*i
    return {e(f(a),f(b))for a,b in E},f(x),f(y),{f(v)for v in C}
def actual(d,src,R):
    n=d['n'];t=len(src)
    G=[map_arm(T,i)for i,T in enumerate(src)]
    E,U,V=set.union(*(F for F,x,y,C in G)),[(x,y)for F,x,y,C in G],[x for F,x,y,C in G]
    assert n==18+11*t and len(set(U0[1]for U0 in U))==1
    assert len(set(V))==t
    assert all((F0&F1)==R for (F0,*_),(F1,*__)in combinations(G,2))
    # The actual common right body is the only overlap of each pair of arm vertex sets.
    labelsets=[{u for ed in F for u in ed}for F,x,y,C in G]
    assert all((X&Y)==set(range(18))for X,Y in combinations(labelsets,2))
    K={e(a,b)for a,b in combinations(V,2)};assert not E&K
    F=pages(d);assert E|K==F
    assert U==list(map(tuple,d['flags']))
    assert len(F)==len(E)+len(K) and (n,len(F))in ((40,209),(51,272))
    return F,U,set(V)
def mode(w,U):
    return sum(1<<i for i,(u,v)in enumerate(U)if w[u]==w[v])
def word(w,n,F,U,k):
    assert len(w)==n and all(0<=z<9 for z in w) and all(w[u]!=w[v]for u,v in F)
    assert mode(w,U)==k
def run():
    J=load('wing.json');R=set.union(*map(es,J['right_pages']));assert len(R)==86
    W=list(map(normalize,J['charts']))
    D=load('doubles.json');G=load('triples.json')
    assert len(D)==len(G)==4
    for d in D:
        src=[W[k]for k in d['source']];F,U,V=actual(d,src,R);a=tuple(d['edge']);assert a==e(*V)
        n=d['n'];Z=d['mode_words']
        for q in (0,1,2):word(Z[str(q)],n,F,U,q)
        assert Z['3'] is None
        word(d['word_before'],n,F-{a},U,3)
        print('40/209 exact-nine, true 18-site sharing; masks {0,1,2}, before held {0,1,2,3}')
    for d in G:
        l,k=d['source'];src=[W[u]for u in D[l]['source']]+[W[k]];F,U,V=actual(d,src,R)
        assert len(V)==3 and set(d['tips'])==V
        e0=tuple(d['held']);assert e0==tuple(D[l]['edge'])
        n=d['n'];Z=d['masks']
        for q in (0,1,2,4):word(Z[str(q)],n,F,U,q)
        assert all(Z[str(q)]is None for q in (3,5,6,7))
        word(d['before_word'],n,F-{e0},U,3)
        print('51/272 exact-nine; masks {0,1,2,4}, before held {0,1,2,3,4}')
if __name__=='__main__':run()
