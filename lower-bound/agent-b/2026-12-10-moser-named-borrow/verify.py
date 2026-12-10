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


def graph(D):
    n=D['n'];P=[set(map(tuple,q))for q in D['pages']]
    assert not P[0]&P[1] and all(0<=u<v<n for Q in P for u,v in Q)
    for p,R in zip(P,D['rot']):plane(n,p,R)
    return set.union(*P)
def word(n,E,w):
    assert len(w)==n and set(w)<=set(range(9)) and all(w[a]!=w[b]for a,b in E)
def main():
    X=json.loads((Path(__file__).parent/'certificate.json').read_text())
    Q=set(range(2,7));W={0,1,7,8,9,10,11};T={0,8,9,12}
    # Two K4-e diamonds sharing hub 11, joined by the far-tip edge 8--9.
    H=set(combinations([2,3,4,5,6],2))|{e(a,b)for a,b in product(Q,W)}
    H|={(0,9),(0,10),(0,11),(9,10),(10,11),(1,7),(1,8),(1,11),(7,8),(7,11),(8,9)}
    assert len(H)==56
    targets={frozenset(Q|S)for S in ({0,7},{0,8},{0,8,9})}
    parent=None
    for d in X['sources']:
        E=graph(d);I={u for u in range(12)if (u,12)in E}
        assert E==H|{(v,12)for v in I} and I in targets
        word(13,E,d['word9'])
        if I-Q=={0,8,9}:
            parent=E;seen=set()
            for w in d['words'].values():
                word(13,E,w);seen.add(w[0]==w[8])
            assert seen=={False,True}
        else:
            p,q=sorted(I-Q)
            for j,w in d['words'].items():
                word(13,E,w);assert (w[p]==w[q])==bool(int(j))
    assert parent
    assert len(X['returns'])==6
    for d in X['returns']:
        E=graph(d);S={u for u in range(13)if (u,13)in E}
        assert E==parent|{(v,13)for v in S} and len(E)==71 and len(S)==7
        assert set(d['borrow'])==(Q|T)-S and len(d['borrow'])==2
        w=d['word9'];word(14,E,w);assert len({w[i]for i in T})==4
        for u in d['borrow']:
            q=w[:];q[13]=w[u];word(14,E,q)
    print('Three native Moser readers and six labelled two-colour returns verified.')
if __name__=='__main__':main()
