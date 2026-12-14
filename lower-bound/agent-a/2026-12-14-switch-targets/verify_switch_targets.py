"""Standard-library replay of colouring and nonbiplanarity certificates.

Only external graph fact: K9 is not the union of two planar graphs.
The seed pages are partial and are not used to prove nonbiplanarity.
"""
from functools import lru_cache
from itertools import combinations, product
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent
def edge(u,v):return (u,v) if u<v else (v,u)
def clique(S):return set(combinations(sorted(S),2))
def read(f):return json.loads((ROOT/f).read_text())
def edges(d):
    E=set(map(tuple,d['edges']))
    assert len(E)==len(d['edges']) and all(0<=u<v<d['n'] for u,v in E)
    if 'pages' in d:
        A,B=(set(map(tuple,P)) for P in d['pages'])
        G=set(map(tuple,d['unplaced']))
        assert not (A&B or A&G or B&G) and A|B|G==E
        assert d['pages_complete']==(not G)
    return E
def proper(d,E,w,k):
    assert len(w)==d['n'] and set(w)==set(range(k)) and all(w[u]!=w[v]for u,v in E)
def verify_switch(d):
    n=d['n'];U=set(range(n));x=d['center'];p,q=d['anchors'];E=edges(d)
    assert d['status']=='CONTROL' and len({x,p,q})==3 and edge(p,q) in E
    F=clique(U)-E;B={e for e in F if x not in e}
    assert F==B|{edge(x,p),edge(x,q)}
    assert all(not clique(S)<=B for S in combinations(sorted(U-{x}),3))
    @lru_cache(None)
    def matching(S):
        if not S:return 0
        v=min(S);T=S-{v}
        return max([matching(T)]+[1+matching(T-{r}) for r in T if edge(v,r)in B])
    assert matching(frozenset(U-{x}))==n-10
    proper(d,E,d['word9'],9)
    for a,w in zip((p,q),d['words'],strict=True):
        proper(d,E,w,9)
        assert w[a]==w[x]
    # No independent triples (the two nonneighbours of x are adjacent).
    # Without matching x to one of its two non-neighbours, the matching
    # deficit leaves at least ten colour classes.
    return E
def mapped(E,M):return {edge(M[u],M[v])for u,v in E}
def verification(d,controls):
    E=edges(d);proper(d,E,d['word10'],10)
    M=d['maps'];V=[];F=[]
    for f,J,x in zip(d['module_files'],M,d['outputs'],strict=True):
        s,S=controls[f];assert len(J)==len(set(J))==s['n'] and J[s['center']]==x
        V.append(set(J));F.append(mapped(S,J))
    return E,V,F
def seal(Q,F,x,q):
    S=set(Q);assert len(S)==9 and {x,q}<=S
    assert clique(S)-F=={edge(x,q)}
    # If x and q are disconnected in either restricted page of F[S],
    # insert their edge as a bridge there, giving a split of K9.
def check_ring(d,c,controls):
    E,V,F=verification(d,controls);p,q=d['anchors'];X=d['outputs'];n=len(X)
    cycle={edge(X[i],X[(i+1)%n])for i in range(n)}
    assert n>=3 and n%2 and E==set.union(*F)|cycle and set.union(*V)==set(range(d['n']))
    for i in range(n):
        s,_=controls[d['module_files'][i]]
        assert [d['maps'][i][a]for a in s['anchors']]==[p,q]
        assert all(V[i]&V[j]=={p,q}for j in range(i))
    i,j=c['adjacent_modules'];assert i!=j and edge(X[i],X[j])in cycle
    for k,Q in zip((i,j),c['seals'],strict=True):
        assert set(Q)<=V[k] and p not in Q
        seal(Q,F[k],X[k],q)
    assert set(c['seals'][0])&set(c['seals'][1])=={q}
    # On the page owning Xi-Xj, use the Xj--q path in the second
    # seal as an exterior return to complete the first missing edge.
def check_mixed(d,c,controls):
    E,V,F=verification(d,controls); x,y=d['outputs']
    O=V[0]&V[1]
    assert len(O)==3 and clique(O)<=F[0]&F[1] and edge(x,y)==tuple(d['bridge'])
    pairs=[set(z)for z in d['anchor_pairs']]
    for i in range(2):
        s,_=controls[d['module_files'][i]]
        assert [d['maps'][i][a]for a in s['anchors']]==d['anchor_pairs'][i]
    todo=set(product(*pairs));H=F[0]|F[1]|{edge(x,y)};A=V[0]|V[1]
    for k,s,U,W,p,q in d['cells']:
        assert 0<s<7 and (p,q)in todo;todo.remove((p,q))
        Z=set(range(k,k+15));assert not A&Z;A|=Z
        for t,J in ((U,range(15)),(W,range(15))):assert set(t)<=set(J)
        H|={(k+u,k+v)for u,v in clique(range(8))-{(0,1)}}
        H|=clique(range(k+8,k+15))
        H|={(k,k+v)for v in range(8,8+s)}|{(k+1,k+v)for v in range(8+s,15)}
        H|={edge(k+v,x if v in U else p)for v in range(15)}
        H|={edge(k+v,y if v in W else q)for v in range(15)}
    assert not todo and H==E and A==set(range(d['n']))
    p,q=c['selected_anchors'];C,D=map(set,c['seals'])
    assert C<=V[0] and D<=V[1] and not C&D
    seal(C,F[0],x,p);seal(D,F[1],y,q)
    cell,= [z for z in d['cells']if z[-2:]==[p,q]]
    R=set(range(cell[0]+8,cell[0]+15));assert sorted(R)==c['right_clique'] and not R&(C|D)
    assert clique(R)<=E and edge(x,y)in E
    assert all(any(edge(v,a)in E for a in Q)for v in R for Q in ((x,p),(y,q)))
    # In each page contract the two disjoint paths furnished by C,D.
    # The projected right K7, two apices, all taps and their bridge give K9.
    # The colour proof instead uses that the full Ore cell needs eight:
    # K8-01 forces 0 and 1 equal in seven colours; the right K7
    # then avoids that colour. One of the four cells forbids both
    # distinct output hues at every vertex in any alleged nine-word.
if __name__=='__main__':
    cs={}
    for p in sorted(ROOT.glob('switch-*.json')):
        d=read(p.name);cs[p.name]=(d,verify_switch(d))
        print('CONTROL',p.name,d['n'],len(cs[p.name][1]))
    verdict=read('structural-verdicts.json')
    G=sorted(p.name for p in ROOT.glob('odd-ring-*.json'))+sorted(p.name for p in ROOT.glob('mixed-nor-*.json'))
    assert set(G)==set(verdict)
    for f in G:
        d=read(f);c=verdict[f]
        assert c['verdict']=='NOT-BIPLANAR'
        (check_ring if f.startswith('odd-ring')else check_mixed)(d,c,cs)
        print(c['verdict'],f,c['seals'])
