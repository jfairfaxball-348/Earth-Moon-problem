"""Check a mounted Hall gate and mixed exact-ten target. Python standard library only."""
from itertools import combinations,product
from pathlib import Path
import json

def e(u,v):
    return tuple(sorted((u,v)))

def plane(n,page,rotation):
    assert len(rotation)==n
    assert all(len(x)==len(set(x))for x in rotation)
    darts={(v,u)for v,ns in enumerate(rotation)for u in ns}
    assert len(darts)==2*len(page) and darts=={d for u,v in page for d in ((u,v),(v,u))}
    todo=set(range(n))
    while todo:
        seed=min(todo);W={seed};stack=[seed]
        while stack:
            for v in rotation[stack.pop()]:
                if v not in W:W.add(v);stack.append(v)
        todo-=W
        if len(W)==1:continue
        L={(u,v)for u,v in darts if u in W}
        m=len(L)//2;f=0
        while L:
            start=min(L);u,v=start
            while True:
                L.remove((u,v));q=rotation[v]
                u,v=v,q[(q.index(u)-1)%len(q)]
                if (u,v)==start:break
            f+=1
        assert len(W)-m+f==2


def K(Q):return set(combinations(sorted(Q),2))
def es(E):return set(map(tuple,E))

def graph(d):
    n=d['n'];P=[es(p)for p in d['pages']]
    assert len(P)==2 and not P[0]&P[1]
    assert all(0<=u<v<n for E in P for u,v in E)
    for p,r in zip(P,d['rot']):plane(n,p,r)
    return P,set.union(*P)

def word(n,E,w,k):
    assert len(w)==n and all(type(x)is int and 0<=x<k for x in w)
    assert all(w[u]!=w[v]for u,v in E)

def template(d,E):
    n=d['n'];C=set(d['clique']);U=set(d['inputs']);u,v,w,a,b=d['roles']
    assert len(C)==7 and a in C and b in C and a!=b
    assert C|U|{u,v,w}==set(range(n)) and len(C)+len(U)+3==n
    F=(K(C)|K([u,v,w])|{e(z,p)for z,p in product(U,[u,v,w])}
        |{e(i,j)for i,J in [(u,C-{a}),(v,C-{a,b}),(w,C-{b})]for j in J}
        |set.union(*(K(g)for g in d['groups'])))
    assert F<=E
    return F

def profile(names,a,b,anchors):
    A=set(names)-{a,b};sa,sb=7,8
    Q=[A|{x}for x in (a,b,sa,sb)]
    ex={};total=0
    # Directly compute by exhaustive extension of the five real input
    # colours and the actual triangle's short lists, not by the formula.
    for x,y in product(range(9),repeat=2):
        good=False
        if x!=y:
            for I in product(sorted(set(range(9))-{x,y}-anchors),repeat=3):
                if len(set(I))!=3:continue
                S=set(I)|{x,y}
                L=[({a,sa,sb}-S),({a,b,sa,sb}-S),({b,sa,sb}-S)]
                if not any(len(set(z))==3 for z in product(*L)):continue
                good=True;break
        expected=x!=y and bool({x,y}&anchors) and any({x,y}<=A0 for A0 in Q)
        assert good==expected
        if good:total+=1
    return total


def dsatur(n,E,k,fixed=None):
    G=[set()for _ in range(n)]
    for u,v in E:G[u].add(v);G[v].add(u)
    D=dict(fixed or {})
    assert all(u not in D or v not in D or D[u]!=D[v]for u,v in E)
    def rec():
        if len(D)==n:return [D[i]for i in range(n)]
        used=set(D.values());rank=lambda x:(len({D[v]for v in G[x] if v in D}),len(G[x]-D.keys()))
        v=max(set(range(n))-D.keys(),key=rank)
        N={D[x]for x in G[v]if x in D}
        # A new colour may be renamed to the smallest unused one.
        unused=set(range(k))-used
        for c in sorted((used|({min(unused)}if unused else set()))-N):
            D[v]=c;p=rec();del D[v]
            if p is not None:return p
    return rec()

def main():
    D=json.loads((Path(__file__).parent/'certificate.json').read_text())
    d=D['ring'];P,E=graph(d);F=template(d,E)
    assert len(E)==113 and d['n']==22
    a,b=d['roles'][-2:];old=set(d['clique'])-{a,b};U=d['inputs'];G=d['groups']
    j=set(d['anchors'][0]);assert len(j)==2 and j<=old and d['anchors'][1:]==[None,None]
    assert E==F|{e(x,y)for x,y in product(G[0][1:4],j)}
    word(d['n'],E,d['word9'],9);word(d['n'],E,d['word8'],8)
    H=[bag[0]for bag in G];assert {e(x,y)for x,y in combinations(H,2)}<=E
    modes=set()
    for W in (old|{v}for v in (a,b,7,8)):
        # After normalising old clique colours by vertex, the two
        # anonymous colours are 7 and 8; the seven old sites are 0..6.
        assert d['clique']==list(range(7))
        for w in product(sorted(W),repeat=3):
            if len(set(w))!=3:continue
            used={w[i]for i in (0,1)}
            L=[W-used-j for _ in range(3)]
            if not any(len(set(z))==3 for z in product(*L)):continue
            assert all(len(W-{w[i],w[(i+1)%3]})>=3 for i in (1,2))
            modes.add(w)
    assert len(modes)==162 and all({w[0],w[1]}&j for w in modes)
    for w in modes:
        assert dsatur(d['n'],E,9,{i:i for i in range(7)}|dict(zip(H,w))) is not None
    A=D['A'];B=D['B'];W=D['target'];_,EA=graph(A);_,EB=graph(B)
    M={int(x):y for x,y in W['description'].items()};assert len(M)==15 and len(set(M.values()))==15
    V={x for f in EA for x in f};assert set(range(A['n']))-V=={11,12}
    M2={int(x):y for x,y in W['global_old_map'].items()}
    assert M2=={i:i for i in range(21)}
    T=EB|{e(M[x],M[y])for x,y in EA}
    assert T==es(W['edges']) and len(T)==124 and W['n']==21
    assert {M[x]for x in A['R'][:5]}==set(B['clique'])-set(B['anchors'])
    assert set(B['hinges'])=={M[13],M[14]}
    for h in (13,14):
        for k in set(range(9))-set(range(5)):
            # Rim/guard colour names 0..4; all outside names symmetric.
            assert dsatur(A['n'],EA,9,dict(zip(A['R'][:5],range(5)))|{h:k})is None
    assert len(T)>6*W['n']-12
    word(W['n'],T,W['word10'],10)
    L=D['lean'];Q=es(L['edges']);S=set(B['hinges'])|set(B['anchors'])
    X=set(B['roles'][:3])|set(B['interior']);Y=set(range(21))-X-S
    assert len(Q)==113 and Q<=T and len(X)==6 and len(S)==4 and Y
    assert not {e(x,y)for x,y in product(X,Y)}&Q
    assert Q&K(S)=={e(*B['hinges']),e(*B['anchors'])}
    assert K(X)|{e(x,y)for x,y in product(X,S)}<=Q
    assert dsatur(21,Q,9) is None
    word(21,Q,L['word10'],10)
    for f in sorted(Q):
        z=dsatur(21,Q-{f},9);assert z is not None
        word(21,Q-{f},z,9)
    assert len(Q)>6*21-14
    print('Native 22/113 mounted gate with 162 projections. Mixed exact-ten 21/124 and edge-critical 21/113 excluded by the Euler and forest-separator bounds.')

if __name__=='__main__':main()
