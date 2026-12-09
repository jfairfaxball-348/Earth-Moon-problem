"""Standard-library verification of the split-spare relay and A/B hinge."""
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
import json

def edge(a,b): return tuple(sorted((a,b)))
def clique(v): return {edge(a,b) for a,b in combinations(v,2)}
def pages(x):
    p=[set(map(tuple,q)) for q in x['pages']]
    assert len(p)==2 and not p[0]&p[1]
    assert all(len(e)==2 and e[0]<e[1] for q in p for e in q)
    assert list(map(len,p))==list(map(len,x['pages']))
    return p
def labelled(r):
    return dict(enumerate(r)) if isinstance(r,list) else {int(a):b for a,b in r.items()}
def sphere(r,expected):
    r=labelled(r)
    assert all(len(q)==len(set(q)) and all(u!=v and u in r[v] for v in q) for u,q in r.items())
    assert {edge(u,v) for u,q in r.items() for v in q}==expected
    allv=set(r)
    while allv:
        u=min(allv); V={u}; todo=[u]
        while todo:
            for w in r[todo.pop()]:
                if w not in V: V.add(w); todo.append(w)
        allv-=V
        if len(V)==1:
            assert not r[u]; continue
        darts={(v,w) for v in V for w in r[v]}
        size=len(darts)//2; faces=0
        while darts:
            start=a,b=min(darts); faces+=1
            while (a,b) in darts:
                darts.remove((a,b)); a,b=b,r[b][(r[b].index(a)+1)%len(r[b])]
            assert (a,b)==start
        assert len(V)-size+faces==2

def comp_rank(V,E,ports,k):
    N={u:{v for v in V if edge(u,v) in E} for u in V}
    C=next(s for s in combinations(V,6) if clique(s)<=E)
    w=dict(zip(C,range(6))); ans={}
    def go(m):
        if len(w)==len(V):
            bits=sum((w[a]==w[b])<<j for j,(a,b) in enumerate(ports))
            if bits not in ans: ans[bits]=w.copy()
            return
        _,_,u,ban=max((len(b),len(N[u]),u,b) for u in V if u not in w
                      for b in [{w[v] for v in N[u] if v in w}])
        for c in range(min(m+1,k)):
            if c in ban: continue
            w[u]=c;go(max(c+1,m));del w[u]
    go(6)
    return ans

def partitions(n,w=()):
    if not n: yield w; return
    for c in range(max(w,default=-1)+2): yield from partitions(n-1,w+(c,))

def hinge_words(A,k=9):
    """Independently exhaust seven-site partitions by private independent sets."""
    E=set.union(*pages(A)); u,v,h=A['site']
    assert (u,v,h)==(20,21,9)
    T=(16,17,18,19,u,v,h); V=sorted(set(range(A['n']))-set(T))
    assert not any(not(clique(t)&E) for t in combinations(V,4))
    cand=[0]+[sum(1<<i for i in t) for k0 in (1,2,3)
              for t in combinations(range(len(V)),k0) if not clique([V[i] for i in t])&E]
    I=[tuple(p for p in cand if p>>i&1) for i in range(len(V))]
    @lru_cache(None)
    def unnamed(S,k):
        if not S:return () if k>=0 else None
        if S.bit_count()>3*k:return None
        u=(S&-S).bit_length()-1
        for R in I[u]:
            if R&S==R and (z:=unnamed(S^R,k-1)) is not None:return (R,*z)
        return None
    ans={}; projections=0
    for w in partitions(7):
        C=dict(zip(T,w))
        if any(C[a]==C[b] and edge(a,b) in E for a,b in combinations(T,2)):continue
        m=max(w)+1
        if m>k:continue
        avail=[sum(1<<i for i,u in enumerate(V) if all(edge(u,v) not in E or c!=c0
                   for v,c in C.items())) for c0 in range(m)]
        opts=[[r for r in cand if r&b==r] for b in avail]
        @lru_cache(None)
        def pick(i,S):
            if i==m:return unnamed(S,k-m)
            if S.bit_count()>3*(k-i):return None
            for R in opts[i]:
                if R&S==R and (z:=pick(i+1,S^R)) is not None:return (R,*z)
            return None
        R=pick(0,(1<<len(V))-1)
        if R is None:continue
        projections+=1
        C.update({u:c for c,r in enumerate(R) for i,u in enumerate(V) if r>>i&1})
        assert len(C)==22 and all(C[a]!=C[b] for a,b in E)
        key=(int(w[4]==w[6]),int(w[0]==w[1])+2*int(w[2]==w[3]),int(w[5]==w[6]))
        ans[key]=C
    assert projections=={7:0,8:154,9:243}[k]
    if k==9:assert set(ans)==set(product((0,1),range(3),(0,1)))|{(0,3,1)}
    elif k==8:assert set(ans)=={(0,0,0),(0,0,1),(0,1,1),(0,2,1),(1,0,0),(1,0,1)}
    return ans

def extend(w,g,mp):
    t={g[u]:w[v] for u,v in mp.items() if v in w}
    assert len(t)==len(set(g[u] for u,v in mp.items() if v in w))
    assert len(t)==len(set(t.values()))
    free=iter(sorted(set(range(9))-set(t.values())))
    for c in range(9):
        if c not in t:t[c]=next(free)
    r=w|{v:t[g[u]] for u,v in mp.items()}
    assert all(r[u]==c for u,c in w.items())
    return r

def verify():
    J=json.loads(Path(__file__).with_name('certificate.json').read_text()); S=J['local']
    P=list(map(pages,S)); V=[s['sites'] for s in S];root=(4,5)
    assert set(V[0])&set(V[1])==set(root)
    assert [list(map(len,p)) for p in P]==[[37,37],[39,40]]
    for i,(s,q,T) in enumerate(zip(S,P,J['ports'])):
        assert [root]+[edge(u,a) for a,H in zip(s['apices'],s['omits']) for u in H]==list(map(tuple,T))
        assert root not in q[0]|q[1]
        assert all(edge(a,b) in q[0]|q[1] for a,b in combinations(s['apices'],2))
        for r,e in zip(s['augment_rot'],q):sphere(r,e|{root})
    X=pages(J['split30'])
    assert X==[P[0][j]|P[1][j] for j in (0,1)]
    for r,p in zip(J['split30']['rot'],X):sphere(r,p)
    D={}
    for k in (7,8,9):
        T=[comp_rank(v,p[0]|p[1],t,k) for v,p,t in zip(V,P,J['ports'])]
        if k!=7:assert [len(t) for t in T]==([20,40] if k==8 else [31,55])
        found={}
        for (u,w),(v,g) in product(*[t.items() for t in T]):
            if (u^v)&1:continue
            f=extend(w,g,{u:u for u in g})
            assert len(f)==30 and max(f.values())<k and all(f[a]!=f[b] for a,b in X[0]|X[1])
            found[u,v]=f
        assert len(found)=={7:0,8:260,9:844}[k]
        D[k]=found
    for j,b in enumerate(J['extracted']):
        Q=pages(b)
        for r,e in zip(b['rot'],Q):sphere(r,e)
        if j==0:assert Q==[P[0][0]|{root},P[0][1]]
        else:
            f=lambda u:4 if u==5 else u
            S0,S1=[{edge(f(a),f(b)) for a,b in R} for R in P[1]]
            assert Q==[S0,S1-S0]
        Z=comp_rank(b['sites'],Q[0]|Q[1],b['ports'],9)
        count=len(b['ports'])
        assert count==4+j and 0 not in Z and all(1<<t in Z for t in range(count))
        assert comp_rank(b['sites'],Q[0]|Q[1],b['ports'],8)
    A=J['hinge']['source']; E=pages(A); Y=list(map(lambda p:set(map(tuple,p)),J['hinge']['preFold']))
    assert Y[0]|Y[1]==E[0]|E[1] and not Y[0]&Y[1]
    for p,r in zip(Y,J['hinge']['preFoldRot']):sphere(r,p|{(9,20)})
    mp={int(u):v for u,v in J['hinge']['map'].items()}
    assert mp[9]==4 and mp[20]==5 and set(mp.values())&set(range(30))=={4,5}
    Z=pages(J['mounted'])
    assert Z==[p|{edge(mp[a],mp[b]) for a,b in y} for p,y in zip(X,Y)]
    for p,r in zip(Z,J['mounted']['rot']):sphere(r,p)
    H=hinge_words(A); H8=hinge_words(A,8); assert not hinge_words(A,7); modes=set()
    s8=next(extend(w,z,mp) for (u,v),w in D[8].items() for (e,g,b),z in H8.items() if e==u%2)
    assert len(s8)==50 and max(s8.values())<8 and all(s8[a]!=s8[b] for a,b in Z[0]|Z[1])
    assert any(e==1 for e,g,b in H8)  # An eight-word survives the original arm quotient.
    for (u,v),w in D[9].items():
        for (e,g,b),z in H.items():
            if u%2!=e:continue
            f=extend(w,z,mp)
            assert len(f)==50 and max(f.values())<9 and all(f[a]!=f[b0] for a,b0 in Z[0]|Z[1])
            modes.add((u,v,g,b))
            if g==3:assert not e and u>>1 and b
    assert len(modes)==5604 and sum(g==3 for u,v,g,b in modes)==540
    w=J['word9'];assert len(w)==50 and set(w)==set(range(9)) and all(w[a]!=w[b] for a,b in Z[0]|Z[1])
    print('VERIFIED 30/153 exact eight, 844 nine-modes; native 15/75 OR4 and 16/78 OR5')
    print('VERIFIED 50/244 exact eight, 122+122 pages, 5604 exact modes, 540 both-guard modes')
if __name__=='__main__':verify()
