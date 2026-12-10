"""Check shared triangle and two-name Hall gate. Python standard library only."""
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

def main():
    D=json.loads((Path(__file__).parent/'certificate.json').read_text())
    results=[]
    for d in D['cycles']:
        P,E=graph(d);assert E==template(d,E)
        n=d['n'];U=d['inputs'];u,v,w,a,b=d['roles']
        word(n,E,d['word8'],8);word(n,E,d['word9'],9)
        assert d['word9'][U[0]] not in {d['word9'][j]for j in d['clique']}
        G=d['groups']
        if len(G)>1:
            assert len(U)==4*len(G) and len(E)==22*len(G)+41
            for i,T in enumerate(G):
                assert len(set(T))==5 and T[-1]==G[(i+1)%len(G)][0]
                assert {e(T[1],T[0]),e(T[0],T[2]),e(T[2],T[3])}<=P[0]
                assert e(T[-1],T[0]) in P[1]
        results.append((n,len(E)))
    d=D['gate'];P,E=graph(d);F=template(d,E)
    a,b=d['roles'][-2:];J=set(d['anchors']);I=set(d['interior']);H=set(d['hinges']);U=set(d['inputs'])
    assert len(I)==3 and len(H)==2 and I|H==U and not I&H
    assert len(J)==2 and J<=set(d['clique'])-{a,b}
    assert E==F|{e(x,y)for x,y in product(I,J)}
    word(d['n'],E,d['word9'],9);word(d['n'],E,d['word8'],8)
    names={j:i for i,j in enumerate(sorted(d['clique']))}
    count=profile(range(7),names[a],names[b],{names[x]for x in J})
    print('Verified cyclic K5 controls',results, 'and native 15/72 Hall gate:',count,'exact ordered hinge modes.')

if __name__=='__main__':main()
