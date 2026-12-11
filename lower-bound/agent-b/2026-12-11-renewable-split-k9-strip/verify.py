"""Replay and extend a native rank-nine strip at 35 edges per eight sites."""
import argparse
from itertools import combinations,product
import json
from pathlib import Path
from rotation_replay import edge,verify_pages
P=Path(__file__).parent
def K(U):return set(combinations(sorted(U),2))
def J(U,V):return {edge(a,b)for a,b in product(U,V)}
def read(name):return json.loads((P/name).read_text())
def connected(F,a,b):
    N={a}
    again=True
    while again:
        old=len(N)
        for u,v in F:
            if u in N or v in N:N.update([u,v])
        again=len(N)>old
    return b in N
def base(D):
    Q=verify_pages(D);F=Q[0]|Q[1]
    rails=[(8,9),(16,17),(24,25)];A={0,1}
    R=K(A)|K(a for a,b in rails)|K(b for a,b in rails)
    for a,b in rails:
        W=range(a-5,a)
        R|=K(W)|J(W,A|{a,b})|{edge(1,a),edge(a,b),edge(0,b)}
    labels=D['old_labels'];a,b=D['fold']
    assert set(labels)==set(range(26))-{2,10,18} and [a,b]==[9,20]
    M={v:q if q<b else a if q==b else q-1 for q,v in enumerate(labels)}
    assert F=={edge(M[a],M[b])for a,b in R} and len(F)==104
    # Eight hues: the three five-cliques each need an anchor/rail match,
    # but the two rail triangles permit at most one of each kind.
    C=D['word9'];assert len(set(C))==9 and all(C[a]!=C[b]for a,b in F)
    assert (8,15)in Q[1] and not connected(Q[1]-{(8,15)},8,15)
    return Q,C

def check_deletions(E,n,R):
    assert set(R)==E
    for e,w in R.items():
        assert len(w)==n and all(0<=x<8 for x in w)
        assert all(w[u]!=w[v]for u,v in E if (u,v)!=e)

def grow(steps,critical=False,balanced=False):
    S=read('strip_balanced.json' if balanced else 'strip.json')
    Q=verify_pages(S);F=Q[0]|Q[1];a0,b0=S['terminals'];p,owner=S['next_quiet']
    assert (a0,b0,p,owner)==(8,9,0,0)
    U={v for v in range(8)if edge(a0,v)in F}
    W={v for v in range(8)if edge(b0,v)in F}
    assert W==({0,7} if balanced else {7}) and U|W==set(range(8)) and not U&W
    assert F==K(range(8))|J([a0],U)|J([b0],W) and len(F)==36
    assert edge(0,1)in Q[1] and not any(b0 in e or p in e for e in Q[0])
    D=read('base_and_first.json');P,w=base(D['base']);a,b,h=8,15,1
    R={tuple(map(int,k.split(','))):v for k,v in read('deletion_words.json').items()}
    check_deletions(P[0]|P[1],len(w),R)
    for step in range(steps):
        n=len(w);e=edge(a,b)
        assert e in P[0]|P[1] and not connected(P[h]-{e},a,b)
        assert w[a]!=w[b]
        M={v:n+v for v in range(8)}|{a0:a,b0:b}
        P=[(R-{e})|{edge(M[u],M[v])for u,v in Q[1 if k==h else 0]}for k,R in enumerate(P)]
        # On h the old sides are disconnected at the hinge. On the
        # other page the imported b-site is isolated. Both gluings are
        # one-vertex sums. An eight-word forces a=b, then restores K9.
        if critical:
            next_words={}
            # Left deletion: a,b differ, so assign a's hue to site 7.
            for f,W0 in R.items():
                if f==e:continue
                assert W0[a]!=W0[b]
                V=[None]*8
                V[min(W)],V[min(U)]=W0[a],W0[b]
                unused=iter(sorted(set(range(8))-{W0[a],W0[b]}))
                for j in range(8):
                    if V[j] is None:V[j]=next(unused)
                next_words[f]=W0+V
            # Right deletion: left a,b agree; delete a core edge or
            # a split spoke to leave a place for their common hue.
            W0=R[e]; assert W0[a]==W0[b]
            colour=W0[a]
            for u,v in F:
                k=edge(M[u],M[v]);V=[None]*8
                if v<8:
                    C=iter(sorted(set(range(8))-{colour}))
                    V[u]=V[v]=next(C)
                    for j in range(8):
                        if V[j] is None:V[j]=next(C)
                else:
                    assert u<8
                    V[u]=colour
                    C=iter(sorted(set(range(8))-{colour}))
                    for j in range(8):
                        if V[j] is None:V[j]=next(C)
                next_words[k]=W0+V
            R=next_words
            check_deletions(P[0]|P[1],n+8,R)
        c=sorted(set(range(9))-{w[a]})
        if balanced:
            j=min(U);k=c.index(w[b])
        else:
            j=7;k=next(i for i in range(8)if c[i]!=w[b])
        c[k],c[j]=c[j],c[k]
        w=w+c
        assert not P[0]&P[1] and all(w[u]!=w[v]for R in P for u,v in R)
        if step==0:
            first=D['balanced_first' if balanced else 'first']
            assert verify_pages(first)==P and first['word9']==w
        a,b,h=M[0],M[1],h^1
        assert not any(a in e for e in P[h])
    return dict(n=len(w),pages=[sorted(Q)for Q in P],word9=w,next_edge=[a,b],next_quiet=h)

def lift():
    old=grow(2,False,True);n=old['n']
    F={tuple(e)for Q in old['pages']for e in Q};u,v=30,31
    assert edge(u,v)in F
    G=F|{(q,n)for q in range(n)if q not in (u,v)}
    for i,w in enumerate((u,v),1):
        N={b if a==w else a for a,b in F if w in (a,b)}
        G|={(n,n+i)}|{(q,n+i)for q in N}
    c=old['word9']+[9,old['word9'][u],old['word9'][v]]
    assert len(G)==228 and len(c)==41 and all(c[a]!=c[b]for a,b in G)
    D=read('base_and_first.json')['balanced_lift']
    assert G==set(map(tuple,D['edges'])) and D['word10']==c
    # A 9-word would give the hub a hue that occurs at old sites only
    # among u,v. Replace it there with the proxy hue to get an 8-word.
    print('exact-ten balanced proxy lift: 41 vertices, 228 edges; its split is not certified')

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--steps',type=int,default=2)
    p.add_argument('--verify-deletions',action='store_true')
    p.add_argument('--balanced',action='store_true')
    p.add_argument('--balanced-lift',action='store_true')
    p.add_argument('--out',type=Path)
    args=p.parse_args()
    assert args.steps>=0
    x=grow(args.steps,args.verify_deletions,args.balanced)
    n=x['n'];m=sum(map(len,x['pages']))
    assert (n,m)==(22+8*args.steps,104+35*args.steps)
    print('native nine-colour donor',n,m,'next port',x['next_edge'],'quiet page',x['next_quiet'])
    if args.verify_deletions:print('all',m,'single-edge deletions replayed with eight colours')
    if args.balanced_lift:lift()
    if args.out:args.out.write_text(json.dumps(x)+'\n')
if __name__=='__main__':main()
