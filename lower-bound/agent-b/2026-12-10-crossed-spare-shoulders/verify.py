"""No solver or planarity library needed. Validates literal rotations, cuts and colour words."""
from collections import Counter,defaultdict
from itertools import combinations,product
from pathlib import Path
import json

E=lambda a,b:tuple(sorted((a,b)))
def comps(G,V):
    R=set(V)
    while R:
        todo=[R.pop()];C=todo.copy()
        for x in todo:
            for y in G.get(x,()):
                if y in R:R.remove(y);todo.append(y);C.append(y)
        yield C

def verify_rotation(n,P,R):
    assert len(R)==n and all(len(A)==len(set(A)) for A in R)
    D={(a,b)for a in range(n)for b in R[a]}
    assert all(a!=b and 0<=b<n and (b,a) in D for a,b in D)
    assert {E(a,b)for a,b in D}==P
    T={};F=Counter()
    for C in comps(dict(enumerate(R)),range(n)):T.update((v,C[0])for v in C)
    seen=set()
    for a,b in sorted(D):
        if (a,b)in seen:continue
        F[T[a]]+=1;x,y=a,b
        while (x,y)not in seen:
            seen.add((x,y));x,y=y,R[y][R[y].index(x)-1]
        assert (x,y)==(a,b)
    for C in comps(dict(enumerate(R)),range(n)):
        m=sum(len(R[v])for v in C)//2
        assert len(C)-m+max(1,F[C[0]])==2

def pages(B):
    n=B['n'];Q=[{tuple(q)for q in p}for p in B['pages']]
    assert not Q[0]&Q[1]
    for p,r in zip(Q,B['rot']):verify_rotation(n,p,r)
    return Q

def main():
    D=json.loads(Path(__file__).with_name('certificate.json').read_text())
    B=D['source_graph'];P0=pages(B);P=pages(D['thin'])
    N=(0,1,3,15,4,5,16,17,29,30)
    C={E(N[a],N[b])for a,b in set.union(*P)}
    K=set(combinations(range(10),2))-{(0,3),(1,2)}
    assert set.union(*P)==K
    def connected_ports(p,ports,n):
        adj={a:{b if a==x else x for x,b in p if a in (x,b)} for a in range(n)}
        assert any(set(ports)<=set(C) for C in comps(adj,range(n)))
    for p in P:connected_ports(p,range(4),10)
    root=[{3,4,5},{15,16,17},{29,30}]
    Cores=[]
    for C0 in D['charts']:
        G=pages(C0);T=set.union(*G);old=C0['old_sites']
        R={(old[a],old[b])if old[a]<old[b]else (old[b],old[a]) for a,b in T}
        assert C<=R
        for p in G:connected_ports(p,[old.index(u)for u in (0,1,3,15)],C0['n'])
        Y=set(C);nc=0
        for i in C0['source_branches']:
            m=B['maps'][i];U=set(m.values())-set(N);K0=root[i]
            Y|={f for f in set.union(*P0) if set(f)<=U|K0 and set(f)&U}
            if i>=2:continue
            h={m[str(a)]for a in range(7,15)}
            H={f for f in R if set(f)<=h}
            universal={v for v in h if sum(v in f for f in H)==7}
            five=h-universal
            assert len(universal)==3 and len(five)==5
            B5={f for f in H if set(f)<=five}
            A5={x:{y for y in five-{x}if E(x,y)in B5}for x in five}
            assert all(len(y)==2 for y in A5.values()) and len(list(comps(A5,five)))==1
            a=K0|universal
            assert len(a)==6 and set(combinations(sorted(a),2))<=R
            assert {E(x,y)for x,y in product(a,five)}<=R
            nc+=1
        assert nc>=1 and R==Y
        mx={a:z for z,a in enumerate(old)}
        assert set(combinations(sorted(mx[u]for u in (0,1,4,5,16,17,29,30)),2))<=T
        modes=set()
        for q,w in C0['modes']:
            assert len(w)==C0['n'] and set(w)<=set(range(9))
            assert all(w[a]!=w[b]for a,b in T)
            assert [w[mx[u]]for u in (4,5,16,17,29,30,0,1)]==list(range(8))
            a,b=w[mx[3]],w[mx[15]];assert tuple(q)==(a-6 if a<8 else a,b-6 if b<8 else b)
            modes.add(tuple(q))
        assert modes=={(1,0),(1,8),(8,0)}
        print('verified',C0['n'],len(T),list(map(len,G)),C0['source_branches'],'exact nine, three modes')
    assert len(D['charts'])==4
if __name__=='__main__':main()
