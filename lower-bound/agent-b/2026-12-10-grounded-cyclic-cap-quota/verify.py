"""Verify the actual same-mark cold quotas over two cyclic crowns."""
from itertools import combinations,product
from pathlib import Path
import json
from rotation import e,rotation

def spheres(Z,key='pages',rot='rot'):
    P=[]
    for es,R in zip(Z[key],Z[rot],strict=True):
        E=set(map(tuple,es));assert len(E)==len(es)
        rotation(R,E);P.append(E)
    assert len(P)==2 and not P[0]&P[1]
    return P

def colour_word(w,E,n):
    assert len(w)==n and all(type(c)is int and 0<=c<9 for c in w)
    assert all(w[u]!=w[v] for u,v in E)

def state(w,flags):
    return sum((w[u]==w[v])<<i for i,(u,v) in enumerate(flags))

D=[json.loads(Path(__file__).with_name(f'{name}-cycle.json').read_bytes()) for name in ('six','seven')]
for z,(k,n,m,page_sizes,states,max_hot) in zip(D,[
    (6,83,451,[222,229],51,4),
    (7,83,450,[223,227],61,5)
],strict=True):
    C=z['crown']; H=z['cap']; RP=spheres(z,'crown_pages','crown_rot')
    assert all(len(r)==11 for r in z['crown_rot'])
    assert C['n']==11 and C['blocks']==[k] and z['mark']==k
    G=list(map(tuple,C['ports']))
    assert G==sorted({e(i,(i+1)%k)for i in range(k)})
    EC=RP[0]|RP[1]
    assert EC==set(combinations(range(11),2))-set(G)
    assert all(e(u,k) in EC for u in range(11)if u!=k)
    # A proper colour class is singleton or one edge of the complement cycle.
    assert not any({e(a,b),e(b,c),e(a,c)}<=set(G)for a,b,c in combinations(range(11),3))
    cw=set()
    for a in range(1<<k):
        ports=[u for i,p in enumerate(G)if a>>i&1 for u in p]
        if len(ports)==len(set(ports)) and len(ports)>=4:
            cw.add(a)
    assert set(map(int,C['words']))==cw
    for a,w in C['words'].items():
        colour_word(w,EC,11);assert int(a)==state(w,G)

    HP=spheres(H);E=HP[0]|HP[1]
    (x,y),(r,t)=H['flags'];w=H['well']
    F=set(H['authority'])
    assert H['n']==15 and len(E)==68 and F==set(range(15))-{x,y,r,t,w}
    assert H['root']==r and H['leaf']==t and H['ctrl']==[x,y]
    J={u for u in F if all(v==u or e(u,v)in E for v in F)}
    assert len(J)==3
    U=sorted(F-J);assert len(U)==7
    Fsmall={e(a,b)for a,b in combinations(U,2)if e(a,b)in E}
    assert not any(all(c[U.index(a)]!=c[U.index(b)]for a,b in Fsmall)
                   for c in product(range(3),repeat=7))
    assert any(all(c[U.index(a)]!=c[U.index(b)]for a,b in Fsmall)
               for c in product(range(4),repeat=7))
    # K3 joined to a 4-chromatic seven-site authority needs seven colours.
    assert all(e(a,b)in E for a in F for b in (r,w))
    assert all(e(a,x)in E or e(a,y)in E for a in F|{r,w})
    assert e(w,t)in E
    assert all(t not in f for f in HP[0]) and all(r not in f for f in HP[1])
    HH=[P.copy()for P in RP];V=set(range(11)); flags=[]
    for i,raw in zip(z['covered'],z['maps'],strict=True):
        M={int(i):a for i,a in raw.items()}
        assert set(M)==set(range(15)) and len(set(M.values()))==15
        p,q=M[r],M[t]
        assert e(p,q)==G[i] and M[x]==k
        assert set(M.values())&V=={p,q,k}
        assert e(k,p)in RP[0] and e(k,q)in RP[1]
        V|=set(M.values());flags.append([k,M[y]])
        for h in (0,1):HH[h]|={e(M[a],M[b])for a,b in HP[h]}
    assert set(z['covered'])==set(range(k)) if k==6 else z['covered']==[0,2,3,4,5,6]
    P=spheres(z);assert P==HH and V==set(range(n)) and z['n']==n
    assert all(len(r)==n for r in z['rot'])
    assert flags==z['flags'] and list(map(len,P))==page_sizes and sum(page_sizes)==m
    Mset={mask for mask in range(1<<len(flags))if any(
         all(not (mask>>i&1 and p>>j&1) for i,j in enumerate(z['covered']))for p in cw)}
    assert len(Mset)==states and max(a.bit_count()for a in Mset)==max_hot
    assert set(map(int,z['words']))==Mset
    # In a nine-word x=y forbids r=t by the seven-colour authority.
    # Restriction to the crown and this local implication give necessity.
    # The explicitly checked whole-board words give sufficiency.
    for a,w in z['words'].items():
        colour_word(w,P[0]|P[1],n)
        assert int(a)==state(w,flags)
    print(n,m,'actual shared mark',k,'exact modes',states,'maximum agreements',max_hot)
