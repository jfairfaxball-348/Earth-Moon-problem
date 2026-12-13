#!/usr/bin/env python3
"""Check genuine dual facial ports, native quota rails and exact weld modes."""
from itertools import combinations,product
from pathlib import Path
from base64 import b85decode
from gzip import decompress
import json
from rotation import edge,edges,sheet
from controls import geom,word
P=Path(__file__).resolve().parent

def K(U):return set(combinations(sorted(U),2))
def rgs(n):
    out=[()]
    for _ in range(n):
        out=[p+(j,) for p in out for j in range(max(p,default=-1)+2)]
    return out

def tile(d):
    E=geom(d);word(d,E,9)
    n=d['n'];A=d['base'];B=d['refs'];C=d['bank']
    assert n==11 and sorted(A+B+C)==list(range(n)) and [len(A),len(B),len(C)]==[3,3,5]
    assert E==K(A)|K(B)|K(C)|{edge(u,v) for u,v in product(A+B,C)}
    G=edges(d['ghosts'],n+2)
    assert G=={(u,n) for u in A}|{(u,n+1) for u in B}
    assert len(d['ghost_rot'])==2
    for q,r in zip(d['pages'],d['ghost_rot']):
        sheet(n+2,edges(q,n)|G,r)
    # A private K5 consumes five colours, leaving at most four for the
    # two actual triangles. Thus their three-colour palettes meet twice.
    print('Dual-facial quota tile',n,len(E),[len(q)for q in d['pages']])
    return E

def assemble(d,t,T):
    Z=[];H=set()
    M=[dict(f)for f in d['maps']]
    assert set.union(*(set(f.values())for f in M))==set(range(d['n']))
    for f in M:
        assert set(f)==set(range(t['n'])) and len(set(f.values()))==t['n']
        assert len(set(f.values()))==len(f)
        H|={edge(f[u],f[v])for u,v in T}
        Z.append(tuple({f[u]for u in t[k]}for k in ('base','refs','bank')))
    return H,Z

def rail(d,t,T):
    E=geom(d);word(d,E,8)
    H,Z=assemble(d,t,T)
    assert not d['periodic'] and E==H and len(Z)==len(d['seams'])-1
    assert all({v for v in d['seams'][i]}==a and {v for v in d['seams'][i+1]}==b for i,(a,b,c) in enumerate(Z))
    partition=d['seams']+[list(c)for a,b,c in Z]
    assert sorted(sum(partition,[]))==list(range(d['n']))
    # Each mapped bank with one seam is a true K8. Along a rail of k
    # tiles, the endpoint 3-sets differ by at most k replacements. Any
    # replacement path extends by colouring each bank independently.
    print('Native exact-eight rail',len(Z),d['n'],len(E),'endpoint overlap at least',max(0,3-len(Z)))

def weld(d,t,T):
    E=geom(d); W=d["word9"]
    assert len(W)==d["n"] and all(0<=c<9 for c in W) and all(W[u]!=W[v]for u,v in E)
    H,Z=assemble(d,t,T)
    assert H<=E and E-H==edges(d['extra'],d['n'])
    A=d['seams'][0];S=d['seams'][1];B=d['seams'][2]
    assert [(a,b)for a,b,c in Z]==[(set(A),set(S)),(set(S),set(B))]
    assert sorted(sum(d['seams'],[])+[u for a,b,C in Z for u in C])==list(range(d['n']))
    R={(i,j)for i,u in enumerate(A+B)for j,v in enumerate(A+B)if i<j and edge(u,v)in E}
    expected={''.join(map(str,w))for w in rgs(6)
              if all(w[i]!=w[j]for i,j in R) and set(w[:3])&set(w[3:])}
    # By two local quota constraints, two endpoint palettes cannot be
    # disjoint. Every boundary word not ruled out by that and real seam
    # edges has its own explicit ordinary-nine extending certificate.
    assert set(d['extension'])==expected
    for p,w in d['extension'].items():
        w=list(map(int,w))
        assert len(w)==d['n'] and all(0<=c<9 for c in w)
        assert all(w[u]!=w[v]for u,v in E)
        assert p==''.join(str(w[u])for u in A+B)
    assert len(expected)==19
    print('Native quota weld with all 19 permitted modes',d['n'],len(E))

def shared(d,t,T,E=None):
    H,Z=assemble(d,t,T)
    A,M,B=(set(q) for q in d['seams'])
    (a,m,X),(m2,b,Y)=Z
    assert (a,m,m2,b)==(A,M,M,B)
    assert len(A|M|B)==9 and not (X|Y)&(A|M|B)
    assert len(X&Y)==d['shared_bank']
    if E is None:
        E=geom(d);word(d,E,8)
        assert E==H
        # An endpoint match is needed by the two local overlaps. The
        # r shared bank labels also need r distinct colours outside both
        # endpoint palettes. These conditions suffice: choose a legal
        # middle triple inside the outer palette union.
        q=max(1,len(X&Y)-3)
        old=len([w for w in rgs(6) if len(set(w[:3]))==len(set(w[3:]))==3
                 and len(set(w[:3])&set(w[3:]))>=q])
        assert len(d['modes'])==old
        print('Shared bank',len(X&Y),d['n'],len(E),'endpoint overlap at least',q)
    return H,(A,M,B),(X,Y)

def fork(d,t,T):
    E=geom(d)
    H,(A,M,B),(X,Y)=shared(d['old'],t,T,E)
    x,y=d['private']; C=set(d['common'])
    assert X-Y=={x} and Y-X=={y} and X&Y==C and len(C)==4
    r,=edges(d['removed'],d['n']); uv,=edges([d['edge']],d['n'])
    s,=set(r)&C; j,=set(r)&M
    new=edges(d['comparisons'],d['n']); assert new<= {edge(a,b)for a,b in product(A,B)}
    assert uv==edge(x,y) and r in H and E==((H-{r})|{uv}|new)
    assert K(C|{x,y})<=E
    assert any(all(edge(a,b)in new for a in A)for b in B)
    # The bank K6 uses six hues. In nine colours the outer left and
    # right palettes can use only the same three residual hues plus,
    # respectively, y or x. An actual whole-row comparison rules out
    # neither side using its private hue. The released middle site j
    # can copy s; the other two cannot use a bank hue.
    assert set(d['mode_words'])=={str(k)for k in (2,3,4,5,6,7)}
    for k,w in d['mode_words'].items():
        assert len(w)==d['n'] and all(0<=c<9 for c in w) and all(w[u]!=w[v]for u,v in E)
        bits=(w[j]==w[s])+2*(w[y]in {w[a]for a in A})+4*(w[x]in {w[b]for b in B})
        assert bits==int(k)
    if 'word8' in d:word(d,E,8)
    print('Released true bank guard with exact OR',d['n'],len(E),[len(q)for q in d['pages']])

if __name__=='__main__':
    d=json.loads(decompress(b85decode(''.join((P/'quotas.b85').read_text().split()))))
    T=tile(d['tile'])
    for f in d['rails']:rail(f,d['tile'],T)
    weld(d['weld'],d['tile'],T)
    for v in d["shared"]:shared(v,d["tile"],T)
    fork(d["fork"],d["tile"],T)
