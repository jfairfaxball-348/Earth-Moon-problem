"""Check genuine virtual rainbows on actual split authority bodies. Python standard library only."""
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

def joined_cycle(E,S,k):
    A={v for v in S if all(v==h or e(v,h)in E for h in S)}
    assert len(A)==k
    H=S-A;assert len(H)==5
    R=E&K(H);assert len(R)==5 and all(sum(v in f for f in R)==2 for v in H)
    assert E==K(A)|{e(a,b)for a,b in product(A,H)}|R

def reachable(E,a,b,skip):
    S={a}
    while True:
        W=S|{v for f in E if skip not in f and set(f)&S for v in f}
        if b in W:return True
        if W==S:return False
        S=W

def main():
    D=json.loads((Path(__file__).parent/'certificate.json').read_text())
    for d in D['triples']:
        P,E=graph(d);n=d['n'];a=d['pivot'];x,y=d['leaves']
        H=set(range(n))-{a,x,y}
        F=E&K(H)
        if n==13:
            joined_cycle(F,H,5)
        else:
            assert n==14 and len(F)==45
            U={z for z in H if all(z==u or e(z,u)in F for u in H)}
            assert len(U)==4
            J=H-U;G=F&K(J);assert len(J)==7 and len(G)==11
            ok=False
            for r in J:
                for u,v in G:
                    if r in (u,v):continue
                    W=G-{e(u,v)}
                    A={u}
                    while True:
                        Q=A|{x for f in W if r not in f and set(f)&A for x in f}
                        if Q==A:break
                        A=Q
                    if len(A)!=3 or v in A:continue
                    A.add(r);B=(J-A)|{r}
                    if G==((K(A)|K(B))-{e(u,r),e(v,r)})|{e(u,v)}:ok=True
            assert ok
            # Hajós of two K4 requires four (in three each restored
            # endpoint copies the shared pivot, violating the bridge).
        C={z for z in H if e(z,x)in E};B=H-C
        assert E==F|{e(z,a)for z in H}|{e(a,x),e(a,y)}|{e(z,x)for z in C}|{e(z,y)for z in B}
        word(n,E,d['word9'],9)
        assert len({d['word9'][z]for z in (a,x,y)})==3
        for g in d.get('quiet_pages',[]):
            assert not reachable(P[g],x,y,a)
        for q in d['ghost_records']:
            f=e(*q['edge'])
            assert f in E
            for p,Q in zip(P,q['rot']):plane(n,p|{f},Q)
        print('virtual rainbow triple',n,len(E),'ghosts',len(d['ghost_records']))
    for d in D['old_docks']:
        P,E=graph(d);n=d['n'];word(n,E,d['word9'],9)
        M={int(u):v for u,v in d['map'].items()};A=d['source'];_,F=graph(A)
        E0={e(M[u],M[v])for u,v in F}
        O={M[i]for i in range(11)}
        joined_cycle(E0&K(O),O,6)
        if 'quartet'in d:
            a,b,c,h=d['quartet'];G=set(d['holes'])
            assert d['pivot']==a and d['reader']==b and G==O-{u for u in O if e(u,b)in E0}
            assert E==E0|{e(c,h)}|{e(x,y)for x,y in product({c,h},G|{a})}
            assert len({d['word9'][u]for u in (a,b,c,h)})==4
        else:
            U=set(d['core']);S=set(d['old_ports']);T=set(d['new_ports'])
            assert E0==(E0&K(O))|K(S)|{e(x,y)for x,y in product(S,O-U)}
            assert E==E0|K(T)|{e(x,y)for x,y in product(T,U)}
            assert len({d['word9'][u]for u in S|T})==4
        print('native physical four-hue read',n,len(E))
    for d in D['rank9']:
        P,E=graph(d);n=d['n'];U=d['outputs'];H=set(d['authority'])
        joined_cycle(E&K(H),H,6)
        R=E&K(U)
        P0=[e(a,b)for a,b in combinations(U,2)if e(a,b)not in R]
        assert len(R)==(4 if d['shape']=='cycle' else 2)
        assert E==(E&K(H))|R|{e(x,y)for x,y in product(H,U)if e(x,y)in E}
        for q in H:assert sum(e(q,z)in E for z in U)==2 and all(e(q,x)in E or e(q,y)in E for x,y in P0)
        word(n,E,d['word9'],9);assert len({d['word9'][x]for x in U})==4
        print('native authority-free virtual quartet',d['shape'],n,len(E))
    d=D['rank9'][0];_,F=graph(d)
    for d in D['widened']:
        _,E=graph(d);n=d['n'];U=set(d['outputs']);O=set(range(11,15));W=U-O
        assert E==F|K(W)|{e(x,y)for x,y in product(O,W)}
        word(n,E,d['word9'],9);assert len({d['word9'][x]for x in U})==len(U)
        print('widened virtual rainbow',len(U),n,len(E))

if __name__=='__main__':main()
