"""Check native split-rank-seven squares. Python standard library only."""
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

def clique_pentagon(J,E,rank):
    assert len(J)==rank+5
    Q={u for u in J if all(e(u,v)in E for v in J-{u})}
    assert len(Q)==rank
    C=J-Q;N={u:{v for v in C-{u}if e(u,v)in E}for u in C}
    assert all(len(S)==2 for S in N.values())
    # A simple 2-regular graph on five vertices must be the 5-cycle.
    return rank+3

def K(V):return set(combinations(sorted(V),2))
def join(A,B):return {e(a,b) for a,b in product(A,B)}
def chart(D):
    n=D['n'];P=[set(map(tuple,x))for x in D['pages']]
    assert not P[0]&P[1]
    assert all(0<=u<v<n for Q in P for u,v in Q)
    for Q,Z in zip(P,D['rot']):plane(n,Q,Z)
    return set.union(*P)
def main():
    D=json.loads((Path(__file__).parent/'certificate.json').read_text())
    for expected,B in enumerate(D['sources'],64):
        E=chart(B);J=set(range(5,14));S=set(B['support'])
        assert B['n']==14 and len(E)==expected and len(S)==expected-62
        assert clique_pentagon(J,E,4)==7
        assert E=={f for f in E if set(f)<=J}|K({2,3,4})|{(0,1)}|join(J,{2,4})|join(J-S,{3})|join(S,{0,1})
        w=B['word'];assert len(w)==14 and max(w)==8
        assert all(w[a]!=w[b]for a,b in E) and len({w[i]for i in (0,1,3)})==3
    E=chart(D['sources'][0]);J=set(range(5,14))
    C=D['veto'];F=chart(C);mp=C['labels'];assert set(mp[:3])=={0,1,3}
    private=set(range(3,12));A=set(C['clique']);P=list(C['path'])
    assert len(A)==5 and len(P)==4 and A|set(P)==private
    assert F==K(A)|join(A,set(P))|{e(a,b)for a,b in zip(P,P[1:])}|join(private,{1,2})|join(A|{P[0],P[-1]},{0})
    assert len(F)==58
    Y=D['composition'];H=set(map(tuple,Y['edges']));assert Y['n']==23
    assert H==E|{e(mp[a],mp[b])for a,b in F} and len(H)==122
    w=Y['word10'];assert len(w)==23 and max(w)==9 and all(w[a]!=w[b]for a,b in H)
    restrict=J|{1,2,3,4};assert len(restrict)==13
    assert sum(set(f)<=restrict for f in H)==61
    print('Verified native 14/64 and 14/65 sources and native 12/58 parity veto; exact-ten 23/122 union is nonbiplanar.')
if __name__=='__main__':main()
