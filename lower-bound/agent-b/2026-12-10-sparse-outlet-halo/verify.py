"""Check actual sparse return halo assemblies. Python standard library only."""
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


def check_sparse(d,E):
    assert d['n']==30 and len(E)==154
    B={f for f in E if f[1]<27}
    assert len(B)==129
    parts=None
    for r in range(27):
        for u,v in B:
            if r in (u,v) or e(u,r) in B or e(v,r) in B:continue
            T=B-{e(u,v)};W={u}
            while True:
                A=W|{b for a,b in T if a in W and b!=r}|{a for a,b in T if b in W and a!=r}
                if W==A:break
                W=A
            if len(W)!=13 or v in W:continue
            L=W|{r};R=set(range(27))-W
            X=(B&K(L))|{e(u,r)};Y=(B&K(R))|{e(v,r)}
            if len(X)==len(Y)==65 and B==((X|Y)-{e(u,r),e(v,r)})|{e(u,v)}:
                parts=(L,R,X,Y);break
        if parts:break
    assert parts
    L,R,X,Y=parts
    for U,F in [(L,X),(R,Y)]:
        m={v:i for i,v in enumerate(sorted(U))}
        assert dsatur(14,{e(m[a],m[b])for a,b in F},8) is None
    # In an 8-word each restored edge would force equality of its ends
    # when deleted. Both equal the shared root, violating the real bridge.
    T=set(range(27,30));O=set(range(27))-{v for t in T for v in range(27) if e(t,v)in E}
    assert O==set(d['exits']) and len(O)==2 and not K(T)&E
    word(30,E,d['word9'],9)
    for w in d['activation']:
        word(30,E,w,9)
        assert len({w[x]for x in T})==1 and w[27] in {w[x]for x in O}
    return O

def main():
    D=json.loads((Path(__file__).parent/'certificate.json').read_text())
    d=D['local'];P=[es(p)for p in d['pages']];S={e(x,6)for x in range(6)}
    assert P[0]&P[1]==S and set.union(*P)==K(range(7))
    for p,r in zip(P,d['rot']):plane(7,p,r)
    O=set()
    for q in d['open']:
        f=e(*q['edge']);O.add(f)
        assert f in K(range(6))
        for p,r in zip(P,q['rot']):plane(7,p|{f},r)
    assert len(O)==9
    sources=[]
    for i,d in enumerate(D['base']):
        _,E=graph(d)
        if i<4:
            U=check_sparse(d,E);sources.append((E,U,None));continue
        A=d['base'];_,F=graph(A);p=check_sparse(A,F)
        T=d['transport'];_,G=graph(T);M={int(x):y for x,y in d['copy_map'].items()}
        assert E==F|{e(M[x],M[y])for x,y in G} and len(E)==205
        C=set(T['authority'])
        assert len(C)==7 and K(C)<=G
        for v in T['wells']:assert {e(v,h)for h in C}<=G
        for (a,b),w0 in zip(T['inputs'],T['wells']):
            assert all(e(a,h)in G or e(b,h)in G for h in C|{w0})
        assert set(d['bridge'])&p=={22} and M[8]==23 and M[10]==22 and M[6]==36
        assert e(23,22)in F and M[9]!=23 and M[11]!=22
        assert T['inputs']==[[8,9],[10,11]] and set(T['wells'])=={6,12}
        for s,w in d['words'].items():
            word(d['n'],E,w,9)
            if w[M[8]]==w[M[9]] and w[M[10]]==w[M[11]]:
                assert w[22]==w[36]
        sources.append((E,{d['uncopied'],36},M))
    for d in D['halos']:
        G,E=graph(d);idx=d['source_index'];F,U,M=sources[idx]
        n=d['n'];Q=set(d['receivers']);assert set(d['outlets'])==U and len(Q)==6
        assert E==F|K(Q)|{e(x,y)for x,y in product(Q,U)}
        for p,a in zip(G,d['outlets']):
            assert {e(x,a)for x in Q}<=p
        a0=min(Q);assert Q==set(range(a0,a0+6))
        assert es(d['open_edges'])=={e(a0+x,a0+y)for x,y in O}
        for w in d['words'].values():
            word(n,E,w,9)
            if len(set(w[27:30]))==1 and (not M or (w[M[8]]==w[M[9]] and w[M[10]]==w[M[11]])):
                assert w[27] in {w[v]for v in U} and all(w[x]!=w[27] for x in Q)
    for d in D['rainbows']:
        G,E=graph(d);idx=d['source_index'];F,U,M=sources[idx]
        Q=set(d['readers']);assert d['n']==44 and len(E)==215 and len(Q)==3
        assert E==F|K(Q)|{e(x,y)for x,y in product(Q,U)}|{e(min(Q),23)}
        f=e(*d['rail']);assert f in K(Q)
        for p,r in zip(G,d['open_rot']):plane(44,p|{f},r)
        for w in d['words'].values():
            word(44,E,w,9)
            if len(set(w[27:30]))==1 and w[M[8]]==w[M[9]] and w[M[10]]==w[M[11]]:
                assert all(w[x]!=w[27]for x in Q)
    print('Verified four direct 36/181 halos, two routed 47/232 halos, and two open 44/215 rainbow returns.')
if __name__=='__main__':main()
