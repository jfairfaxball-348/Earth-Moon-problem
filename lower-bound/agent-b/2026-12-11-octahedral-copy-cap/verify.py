"""Verify the octahedral copy-clause and any supplied native mounts."""
import itertools as I,json
from pathlib import Path
from rotation_replay import edge as E,verify_pages
D=Path(__file__).resolve().parent

def old_colour(V,F,w,k=9):
    return len(w)==V and all(0<=c<k for c in w) and all(w[u]!=w[v] for u,v in F)

def lists(n,F,w):
    return [set(range(9))-{w[t] for t in range(n) if E(u,t) in F} for u in range(n,n+6)]

def extend(L):
    if not L:return True
    S,*R=sorted(L,key=len)
    return any(extend([T-{c} for T in R]) for c in S)

def cap():
    d=json.loads((D/'cap.json').read_text())
    F=verify_pages(d);n=7
    U=list(range(n,n+6));V=set(range(n))
    O={e for e in F if max(e)<n}
    assert d['n']==13 and tuple(map(len,d['pages']))==(21,30)
    assert set(I.combinations(U,2))<=F
    assert O==set(I.combinations(range(4),2))|{E(i+3,j)for i in range(1,4)for j in range(1,4)if j!=i}
    for i,u in enumerate((7,8,9)):
        assert {v for v in V if E(u,v) in F}==set(range(4))
    for i,u in enumerate((10,11,12)):
        k=(i+2)%3+1
        assert {v for v in V if E(u,v) in F}==set(range(4))-{k}|{k+3}
    assert old_colour(13,F,d['word9'])
    p=0;l=0
    for t in I.product(range(9),repeat=3):
        w=[0,1,2,3,*t]
        if not old_colour(n,O,w):continue
        L=lists(n,F,w);assert all(len(S)>=5 for S in L)
        nope=(t==(1,2,3))
        assert extend(L)==(not nope)
        p+=1;l+=nope
    assert p==343 and l==1
    print('13/51, planar pages 21+30; 342/343 fixed-K4 words extend, exactly the intended triple copy does not.')

def mounts():
    if not (D/'mounts.json').exists():return
    for d in json.loads((D/'mounts.json').read_text()):
        F=verify_pages(d);n=d['n']-6;V=set(range(n));U=set(range(n,n+6))
        O={e for e in F if max(e)<n}
        assert O=={tuple(e)for p in d['old_pages']for e in p}
        assert all(E(a,b) in F for a,b in I.combinations(U,2))
        assert all(sum(E(a,t) in F for t in V)==4 for a in U)
        assert old_colour(n,O,d['blocked']) and not extend(lists(n,F,d['blocked']))
        assert old_colour(n+6,F,d['word9'])
        if 'sulanke'in d:
            C,T=d['sulanke']
            assert len(set(C+T))==11 and len(C)==6 and len(T)==5
            assert {E(i,j)for i,j in I.combinations(C,2)}<=O
            assert {E(i,j)for i,j in I.product(C,T)}<=O
            assert {E(i,j)for i,j in zip(T,T[1:]+T[:1])}<=O
            print('Preserved Sulanke subgraph certifies exact nine for the old and extended graph.')
        print(n+6,len(F),'all six private vertices have four contacts; one old word blocked, native nine-word verified.')
def array():
    d=json.loads((D/'array.json').read_text())
    F=verify_pages(d);n=d['old_n'];V=set(range(n))
    assert (d['n'],n,len(F),list(map(len,d['pages'])))==(93,51,520,[260,260])
    assert old_colour(93,F,d['word9'])
    C,T=d['sulanke']
    assert len(C)==6 and len(T)==5 and len(set(C+T))==11 and set(C+T)<=V
    assert {E(i,j)for i,j in I.combinations(C,2)}|{E(i,j)for i,j in I.product(C,T)}|{E(i,j)for i,j in zip(T,T[1:]+T[:1])}<=F
    old={e for e in F if max(e)<n}
    assert [r['first']for r in d['caps']]==list(range(51,93,6))
    for r in d['caps']:
        W=range(r['first'],r['first']+6); Z=set(W)
        w=r['blocked_word'];assert old_colour(n,old,w)
        assert set(I.combinations(W,2))<=F
        assert all(u in Z|V and v in Z|V for u,v in F if u in Z or v in Z)
        L=[]
        for u in W:
            N={v for v in V if E(u,v) in F};assert len(N)==4
            L.append(set(range(9))-{w[v]for v in N})
        assert all(len(t)==5 and t==L[0] for t in L) and not extend(L)
    R=set(range(93))
    while sweep:={u for u in R if sum(E(u,v) in F for v in R-{u})<9}:R-=sweep
    Q=d['core'];P=verify_pages(Q);V=sorted(R);b=dict(zip(V,range(len(V))))
    assert V==Q['original_labels'] and len(V)==85 and len(P)==470
    for pa,pb in zip(d['pages'],Q['pages']):
        assert {E(b[u],b[v])for u,v in pa if u in b and v in b}==set(map(tuple,pb))
    assert old_colour(85,P,Q['word9'])
    assert all(set(range(r['first'],r['first']+6))<=R for r in d['caps'][:6])
    print('Seven caps in a 93/520 array. Induced 85/470 core keeps all sites of six caps; both are exactly nine-chromatic.')

if __name__=='__main__':cap();mounts();array()
