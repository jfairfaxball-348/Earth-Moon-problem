#!/usr/bin/env python3
"""Replay real edge lifts, both rotations and parent-palette row obstructions."""
from itertools import combinations
from pathlib import Path
from base64 import b85decode
from gzip import decompress
import json
from controls import geom
from rotation import edge,edges
P=Path(__file__).resolve().parent

def faces(R):
    U={(u,v)for u,N in enumerate(R)for v in N}
    M={};j=0
    while U:
        a=min(U);u,v=a
        while (u,v) in U:
            M[u,v]=j;U.remove((u,v))
            u,v=v,R[v][(R[v].index(u)-1)%len(R[v])]
        assert a==(u,v);j+=1
    return M

def path(F,V,Q):
    assert len(V)>=2 and len(set(V))==len(V) and len(Q)==len(V)-1
    steps=[frozenset((a,b))for a,b in zip(V,V[1:])]
    actual=[]
    for u,v in Q:
        actual.append(frozenset((F[u,v],F[v,u])))
    assert sorted(map(sorted,actual))==sorted(map(sorted,steps))

def word(d,E):
    w=d['word9'];assert len(w)==d['n'] and all(0<=c<9 for c in w)
    assert all(w[u]!=w[v]for u,v in E)

def cover(d):
    E=geom(d);word(d,E)
    src=d['source'];E0=geom(src);word(src,E0)
    n=src['n'];k=d.get('degree',2)
    assert d['n']==k*n
    Q=[edges(q,n)for q in src['pages']]
    R=[faces(r)for r in src['rot']]
    target=[set()for _ in Q];trees=[]
    for h in (0,1):
        if 'sheet_slits' in d:
            strips=d['sheet_slits'][h]
        else:
            J=d['dualpaths'][h]
            strips=[(0,1,J,d['switched'][h])] if J else []
            assert J or not d['switched'][h]
        seen=[set()for _ in range(k)]
        T={};tree=set()
        for i,j,S,sw in strips:
            assert 0<=i<j<k and (i,j)not in tree
            W=edges(sw,n)
            assert W<=Q[h] and W.isdisjoint(T)
            path(R[h],S,W)
            ends={S[0],S[-1]}
            assert not ends&(seen[i]|seen[j])
            seen[i]|=ends;seen[j]|=ends
            T.update({e:(i,j)for e in W})
            tree.add((i,j))
        trees.append(tree)
        if 'sheet_slits' in d:
            U={0}
            while (V:=U|{b for b in range(k)if any(edge(a,b)in tree for a in U if a!=b)})!=U:U=V
            assert len(tree)==k-1 and len(U)==k
        for u,v in Q[h]:
            for i in range(k):
                j=i
                if (u,v)in T and i in T[u,v]:j=sum(T[u,v])-i
                target[h].add(edge(k*u+i,k*v+j))
    if 'sheet_slits' in d:assert trees[0]!=trees[1]
    extra=set()
    for e,h,*flag in d['extra']:
        q=tuple(e);u,v=q
        assert q not in extra|target[0]|target[1]
        assert h in (0,1)
        if u//k==v//k:assert u%k!=v%k
        else:assert edge(u//k,v//k)in E0
        if flag:assert flag==[u//k==v//k]
        target[h].add(q);extra.add(q)
    assert target==[edges(q,d['n'])for q in d['pages']]
    if d.get('parent_permutation_blocked'):
        a,b,c=d['blocked_row'];w=src['word9']
        assert a!=b
        H={w[v//k]for u,v in E|{(v,u)for u,v in E}
           if u%k==a and v%k==b and w[u//k]==c}
        assert H==set(range(9))
        # A relabelling of the parent word on copy b uses all colours
        # in its nine slots. Every slot touches the indicated class
        # on copy a. That class then has no colour, a Hall obstruction.
        # The separate proper word is not subject to that restriction.
    print('Verified actual spherical lift',k,d['n'],len(E),'reserved/cross contacts',len(extra),bool(d.get('blocked_row')))

def quotient(d):
    h=d['source'];E=geom(d);word(d,E)
    K=geom(h);word(h,K)
    F=edges(d['input_edges'],h['n'])
    # Input is the parent two-lift, with either all checked extras or none.
    real={tuple(x[0])for x in h['extra']}
    assert F in (K,K-real)
    Q=d['groups'];assert len(Q)==d['n'] and sorted(sum(Q,[]))==list(range(h['n']))
    M={u:i for i,S in enumerate(Q)for u in S}
    W={z//2 for S in Q if len(S)>1 for z in S}
    assert all(len(S)==1 or S==[2*(S[0]//2),2*(S[0]//2)+1] for S in Q)
    assert W==set(d['merged_vertices'])
    e=tuple(d['held'][0]);t=d['base_fibre_compared']
    assert t not in W and e==edge(M[2*t],M[2*t+1])
    w=h['source']['word9']
    assert any(w[u]==w[t]for u in W)
    assert E=={edge(M[u],M[v])for u,v in F}|{e}
    # The retained shared label identifies two copies of one parent
    # colour; the real reserved edge compares another fibre of that
    # same parent colour. Literal parent relabellings are impossible.
    print('Verified actual fibre weld',d['n'],len(E),len(W))

def fractional(d):
    cover(d);n=d['n'];E=edges(d['edges'],n)
    w=d['weight'];cap=d['cap']
    assert len(w)==n and all(isinstance(x,int) and x>=0 for x in w)
    assert sum(w)==9*cap and cap>0
    U=[u for u,c in enumerate(w)if c>0]
    assert len(U)<=18
    m=0
    for k in range(len(U)+1):
        for S in combinations(U,k):
            if all(edge(a,b)not in E for a,b in combinations(S,2)):
                m=max(m,sum(w[u]for u in S))
    assert m==cap
    # Zero-weight vertices can be ignored when checking independent capacity.
    # Total 9*cap and an ordinary nine-word prove exact fractional nine.
    print('Verified fractional-nine lift',n,len(E),'mass',sum(w),'independent cap',cap)

if __name__=='__main__':
    d=json.loads(decompress(b85decode(''.join((P/'covers.b85').read_text().split()))))
    for z in d['covers']:cover(z)
    for z in d.get('welds',[]):quotient(z)
    for z in d.get("weighted",[]):fractional(z)
