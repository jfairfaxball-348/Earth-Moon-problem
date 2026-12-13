"""Standard-library replay of actual appearance caps, panel rotations, and exact-ten colour words."""
from itertools import combinations,product
from pathlib import Path
import json
from rotation import sheet
P=Path(__file__).parent
def e(a,b):return tuple(sorted((a,b)))
def K(S):return set(combinations(sorted(S),2))
def join(A,B):return {e(u,v)for u,v in product(A,B)}
def edges(d):
    E=set(map(tuple,d['edges']));assert len(E)==len(d['edges']) and all(0<=u<v<d['n'] for u,v in E)
    return E
def near(d,U,E,k):
    V=sorted(U,key=lambda v:-sum(e(v,u)in E for u in U-{v}))
    A={v:set()for v in V}
    for u,v in K(U)&E:A[u].add(v);A[v].add(u)
    w={}
    def go(i,num):
        if i==len(V):return True
        a=V[i];bad={w[v]for v in A[a]&w.keys()}
        for j in range(min(k,num+1)):
            if j in bad:continue
            w[a]=j
            if go(i+1,max(num,j+1)):return True
            del w[a]
        return False
    return go(0,0)
def proper(E,n,W,k):
    return len(W)==n and len(set(W))==k and all(W[u]!=W[v]for u,v in E)
def cap(E,B,H):
    # Count DISTINCT arm indices, once each. An independent hue class can be represented by one site per hit arm.
    V=[(v,i)for i,S in enumerate(B)for v in S if all(e(v,h)not in E for h in H)]
    def walk(X,m):
        out=m
        for j,(v,i) in enumerate(X):out=max(out,walk([(u,k)for u,k in X[j+1:]if k!=i and e(u,v)not in E],m+1))
        return out
    return walk(V,0)
def check(d):
    E=edges(d);n=d['n'];B=d['base'];A=d['arms'];H=d.get('hub',[0,1]);k=len(B)
    assert sorted(H+sum(B,[])+sum(A,[]))==list(range(n))
    assert K(H)<=E and all(len(S)==2 and K(S)<=E for S in B)
    for U,V in zip(A,B):
        assert join(U,V)<=E and not near(d,set(U),E,5) and near(d,set(U),E,6)
    o=[sum(not join(A[i],[h])<=E for i in range(k))for h in H]
    # For a hub hue, ignore which nonuniversal arms could actually use it;
    # the base supports alone contribute at most the true independence hit cap.
    c=[cap(E,B,[h])for h in H]
    assert 7*k+sum(o)+sum(c)<8*k
    assert proper(E,n,d['word10'],10)
    print('exact ten via actual appearance count:',n,len(E),'available',7*k+sum(o)+sum(c),'required',8*k)
def link(d,Q):
    E=edges(d);a=Q['root'];Y=set(Q['clique']);assert len(Y)==8 and a not in Y and K(Y)<=E
    missing={v for v in Y if e(a,v)not in E}
    assert {c for c,Z in Q['folds']}==missing and missing
    for c,Z in Q['folds']:
        Z=set(Z);assert len(Z)==8 and not Z&(Y|{a}) and K(Z)<=E
        assert all(e(a,v)in E or e(c,v)in E for v in Z)
def replay():
    D=json.loads((P/'evidence.json').read_text())
    for d,Q in zip(D['original'],D['links']):
        E=edges(d); n=d['n']; assert proper(E,n,d['word10'],10)
        if 'hub_pass' in d:
            B=d['base'];A=d['pendant'];H={0,1,2}
            assert sorted(list(H)+sum(B,[])+sum(A,[]))==list(range(n))
            assert {(0,1),(1,2)}<=E and (0,2)not in E
            assert all(join(U,V)<=E and K(V)<=E and not near(d,set(U),E,5) for U,V in zip(A,B))
            D0=[U+V for U,V in zip(A,B)]
            for group in ([[0,2],[1]],[[0],[1],[2]]):
                assert (9-len(group))*len(B)+sum(cap(E,D0,h)for h in group)<8*len(B)
        else:check(d)
        link(d,Q)
        print('older candidate closed by validated layerwise linking:',d['n'],len(d['edges']))
    for f in ('path-variants.json','two-rail-targets.json','clusters-3.json','clusters-4.json','clusters-5.json'):
        for d in json.loads((P/f).read_text()):
            check(d)
            if 'base_groups' not in d:continue
            Q=d['base_groups']; H=d['hub']; B=d['base']; A=d['arms']
            q=len(Q); V=set(sum(B,[]));E=edges(d)
            assert len(B)==2*q+1 and sorted(sum(Q,[]))==sorted(V)
            assert sorted(map(len,Q))==[4]*(q-2)+[5,5]
            assert E&K(V)=={e(*v)for v in B}|set.union(*(K(v)for v in Q))
            assert all(any(t in Q[x]for t in s) and any(t in Q[y]for t in s) and x!=y for (x,y),s in zip(d['group_incidence'],B))
            assert E&join(V,H)==set() and all(join(U,H)<=E for U in A)
            assert 6*d['n']-12-len(E)==10*q-1-4*len(d['mixed'])
    for d in json.loads((P/'two-rail-targets.json').read_text()):
        if d['n']!=50 or len(d['edges'])!=285:continue
        E=edges(d);H=set(d['hub']);assert len(d['arms'])==5
        for U,B in zip(d['arms'],d['base']):
            B=set(B);U=set(U);S=B|H
            assert E&K(S)==K(B)|K(H)
            assert not E&join(U,set(range(d['n']))-U-S)
        assert 6*d['n']-12-len(E)<2*((len(d['arms'])+1)//2)
    # A native nonliteral panel with exact rank eight, useful under a different arm assembly.
    for d in D['panels']:
        E=edges(d);Q=[set(map(tuple,q))for q in d['pages']]
        assert len(Q)==2 and Q[0]|Q[1]==E and not Q[0]&Q[1] and len(E)==57
        for q,R in zip(Q,d['rot']):sheet(d['n'],q,R)
        U=set(range(12))-set(d['ports'])
        assert not near(d,U,E,5) and near(d,U,E,6)
        assert d['n']==12 and all(e(u,v)in E for u,v in product(U,d['ports']))
        assert len(set(d['ports']))==4
        p,q,r,s=d['ports'];assert E&K([p,q,r,s])=={e(p,q),e(r,s)}
        assert proper(E,12,d['word8'],8)
        print('native nonliteral 12/57 panel requires eight; two actual disjoint port edges')
if __name__=='__main__':replay()
