from pathlib import Path
import json,itertools as I

def e(a,b):return tuple(sorted((a,b)))
def K(V):return set(I.combinations(sorted(V),2))
def join(A,B):return {e(a,b)for a,b in I.product(A,B)}
def proper(E,n,w,k):
 assert len(w)==n and all(0<=a<k for a in w)
 assert all(w[u]!=w[v]for u,v in E)
def rot(P,R,n):
 assert len(R)==n and all(len(x)==len(set(x))for x in R)
 T={(u,v)for u,N in enumerate(R)for v in N}
 assert T=={(a,b)for u,v in P for a,b in ((u,v),(v,u))}
 C=set(range(n));U=set(T)
 while C:
  j=min(C);S={j};C.remove(j);Q=[j]
  for v in Q:
   for u in R[v]:
    if u in C:C.remove(u);S.add(u);Q.append(u)
  if len(S)==1:continue
  F=0;E0=sum(len(R[v])for v in S)//2
  for v in S:
   for u in R[v]:
    if (v,u) not in U:continue
    F+=1;t=(v,u);i,j=t
    while (i,j) in U:
     U.remove((i,j));i,j=j,R[j][(R[j].index(i)-1)%len(R[j])]
    assert (i,j)==t
  assert len(S)-E0+F==2
 assert not U


def draw(d):
 n=d['n'];E=set(map(tuple,d['edges']));P=[set(map(tuple,p))for p in d['pages']]
 assert all(0<=a<b<n for a,b in E) and len(E)==len(d['edges'])
 assert len(P)==2 and not P[0]&P[1] and P[0]|P[1]==E
 for p,r in zip(P,d['rot']):rot(p,r,n)
 proper(E,n,d['word9'],9)
 return E,P

def spectrum(F, J):
    S=list(range(20,27))
    A=[{v for v in range(19) if e(u,v) in F} for u in range(19)]
    Masks=[127 ^ sum(1<<k for k,v in enumerate(S) if e(u,v) in F) for u in range(19)]
    def independent(Y, I=frozenset()):
        yield I
        while Y:
            v=min(Y)
            Y=Y-{v}
            yield from independent(Y-A[v], I|{v})
    def hit(M, requirements=()):
        # Standalone list search: branch first on a required hue with few eligible sites,
        # or on a vertex with few colours, whichever is tighter.
        M=dict(M)
        if any(not L for L in M.values()):return False
        if not M:return not requirements
        t=min(M,key=lambda v:(M[v].bit_count(),-len(A[v]&M.keys()),v))
        domain=[(t,1<<k)for k in range(7)if M[t]>>k&1]
        for U,c in requirements:
            short=[(v,c) for v in U if M.get(v,0)&c]
            if not short:return False
            if len(short)<len(domain):domain=short
        for v,b in domain:
            N={u:(L&~b if u in A[v] else L)for u,L in M.items()if u!=v}
            R=[(U,c)for U,c in requirements if not(b==c and v in U)]
            if hit(N,R):return True
        return False
    old=set(); strict=set(); live=set()
    for U in independent(set(range(19))):
        if not U:continue
        M={v:Masks[v] for v in range(19) if v not in U}
        key=tuple(sorted(U))
        if not hit(M):continue
        old.add(key)
        Req=[(T & set(M), 1<<i) for T in J for i,v in enumerate(S) if v not in T]
        if 2 in U and all(U&T for T in J) and hit(M,Req):strict.add(key)
        if 2 not in U or any(not U&T for T in J):
            live.add(key)
        else:
            for T,c in Req:
                if hit({v:L&~c if v in T else L for v,L in M.items()}):
                    live.add(key);break
    assert strict|live==old
    return [sorted(old),sorted(strict),sorted(live)]

def check_shadow(g):
    E,P=draw(g);t=g.get('anchor',2 if g.get('label')=='body-2'else None)
    K=set(range(20,27));assert {v for v,j in E if j==27}==K|({t}if t is not None else set())
    base,A=draw(g['source']); H={q for q in E if q[1]<27}
    assert H<=base and all(u<19<v for u,v in base-H)
    assert K and join([19],range(19))<=H
    assert set(I.combinations(range(19,27),2))<=H
    assert not rank8_colouring_of_cone(H)
    print('literal seven-selector shadow',t,len(E),list(map(len,P)))

def verify(data):
    for g in data['plain']:check_shadow(g)
    g=data['closed'];s=g['source'];check_shadow(s)
    E,P=draw(g);F,Q=draw(s)
    H={q for q in E if q[1]<28}
    cut=[(h,tuple(e))for h,e in g['cuts']]
    assert H==F-{e for h,e in cut}
    assert all({e for e in P[h]if e[1]<28}==Q[h]-{e for j,e in cut if j==h}for h in range(2))
    assert all(u<19<v<27 for h,(u,v)in cut)
    assert (27,28) in E and (19,28) not in E
    Z={u for u,v in E if v==28 and u<27}
    H0={e for e in H if e[1]<27}
    for w in g['strict']:
        proper(H0,27,w,9)
        assert w[2]==7 and w[19]==8 and set(w[20:27])==set(range(7))
        assert {w[u]for u in Z}==set(range(8))
        proper(E-{(27,28)},29,w+[8,8],9)
        proper(E-{(2,27)},29,w+[7,8],9)
    D=spectrum(H0,[Z])
    counts=[len(T)for T in D]+[sum(2 in z for z in D[0])]
    if 'counts' in data:assert counts==data['counts']
    print('native fixed-shadow close',len(E),list(map(len,P)),sorted(Z),'support census',counts)

    r=data['one_indirect'];R,B=draw(r)
    assert R==E|{(21,28)}
    assert B==[P[0]|{(20,22)},P[1]-{(20,22)}|{(21,28)}]
    Z1={u for u,v in R if v==28 and u<27}
    w=data['one_witness']
    proper(H0,27,w,9)
    assert w[2]==7 and w[19]==8 and w[21]==1
    assert {w[u] for u in Z}==set(range(8))-{1}
    assert {w[u] for u in Z1}==set(range(8))
    proper(E,29,w+[8,1],9)
    proper(R-{(27,28)},29,w+[8,8],9)
    Y=spectrum(H0,[Z1])
    c=list(map(len,Y))
    if 'one_counts' in data:assert c==data['one_counts']
    print('native one-hue comparison',len(R),list(map(len,B)),c)

def rank8_colouring_of_cone(F):
    W=set(range(19)); adj={v:{u for u in W if e(u,v) in F}for v in W}
    def fit(U,left):
        if not U:return True
        if not left:return False
        x=max(U,key=lambda v:len(U&adj[v]))
        def independent(S,T):
            if not S:
                yield T;return
            y=min(S);S=S-{y}
            yield from independent(S-adj[y],T|{y})
            yield from independent(S,T)
        return any(fit(U-T,left-1) for T in independent(U-{x}-adj[x],{x}) if not any(not(adj[y]&T)for y in U-T))
    return fit(W,7)
if __name__=='__main__':
    verify(json.loads(Path(__file__).with_name('graph.json').read_text()))
