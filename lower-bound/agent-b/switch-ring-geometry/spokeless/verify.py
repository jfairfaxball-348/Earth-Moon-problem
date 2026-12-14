"""Independent standard-library audit: switch, no-spoke, matching and barrier."""
import itertools as I,json,sys
from pathlib import Path
D=Path(__file__).parent
sys.path.insert(0,str(D.parent))
from replay import edge,pairs,component,graph,word,rotation_check,sealed

def verify(d):
    n=d['n']; E=graph(d);x=d['center'];p,q=d['anchors'];V=set(range(n));old=V-{x}
    assert 12<=n<=19 and len({x,p,q})==3 and {x,p,q}<=V
    assert len(E)<=6*n-12
    F=pairs(V)-E;H={z for z in F if x not in z}
    assert {v for v in old if edge(x,v) in F}=={p,q}
    assert edge(p,q) in E and not any(pairs(A)<=F for A in I.combinations(V,3))
    assert all(pairs(A)&H or {p,q}<=set(A) for A in I.combinations(old,8))
    M={tuple(a)for a in d['matching']};assert len(M)==n-10 and M<=H
    assert len(set().union(*map(set,M)))==2*len(M)
    S=set(d['tutte_barrier']);U=old-S;odd=0
    while U:
        T=component(H,U,min(U));U-=T;odd+=len(T)%2
    assert (len(old)+len(S)-odd)//2==n-10
    for w in d.get('words',[]):word(w,E,n,9);assert w[x] in [w[p],w[q]]
    if 'word9' in d:word(d['word9'],E,n,9)
    if d.get('pages_complete'):
        P=[{tuple(z)for z in a}for a in d['pages']]
        assert len(P)==2 and P[0]|P[1]==E and not P[0]&P[1]
        for a,r in zip(P,d['rot']):rotation_check(a,r,n)
        assert d['sealed']==[sealed(a,n,x,p,q)for a in P]

if __name__=='__main__':
    for p in sys.argv[1:]:
        X=json.loads(Path(p).read_text());X=X if isinstance(X,list)else [X]
        for d in X:verify(d)
        print('verified',len(X),p)
