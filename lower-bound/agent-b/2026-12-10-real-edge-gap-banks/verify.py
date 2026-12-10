from itertools import combinations,product
import json, functools, collections, gzip, base64
from pathlib import Path
def e(a,b):return tuple(sorted((a,b)))
def K(A):return set(combinations(sorted(A),2))
V=set(range(10)); holes={(0,1),(2,3),(4,5)}; F=sorted(K(V)-holes)
A={2,4};W=V-A-{6}
X={e(a,b)for a,b in product(A,W)}&set(F)
assert len(F)==42 and len(X)==12
bits={f:1<<i for i,f in enumerate(F)};full=(1<<len(F))-1
raw=gzip.decompress(base64.b64decode(Path(__file__).with_name('cuts.base64').read_bytes()))
assert len(raw)%6==0
D0=[]
for i in range(0,len(raw),6):
 m=int.from_bytes(raw[i:i+6],'little');assert 0<m<(1<<43)
 j=m>>42
 D0.append((j,[f for f in F if m&bits[f]]))
def kur(F):
    assert len(F)==len(set(F))
    F=set(F)
    while True:
        V={x for f in F for x in f}
        q=next((v for v in V if sum(v in f for f in F)==2),None)
        if q is None:break
        R=[f for f in F if q in f]
        a,b=sorted(set(R[0]+R[1])-{q})
        assert (a,b)not in F
        F=(F-set(R))|{(a,b)}
    V={x for f in F for x in f}
    if len(V)==5 and F==K(V):return
    assert len(V)==6 and len(F)==9
    a=min(V);V1={u if v==a else v for u,v in F if a in (u,v)}
    assert len(V1)==3 and F=={e(u,v)for u,v in product(V1,V-V1)}
cl=set()
for h,L in D0:
    assert h in (0,1)
    q=list(map(tuple,L));kur(q)
    assert set(q)<=set(F)
    m=sum(bits[x]for x in q)
    cl.add((m,0)if h else (0,m))
fixed=sum(bits[f]for f in X)
print('verified',len(cl),'distinct explicit obstructions',flush=True)
calls=0
@functools.lru_cache(None)
def check(Y,N):
    global calls
    calls+=1
    while True:
        if Y&N or Y.bit_count()>24 or N.bit_count()>24:return False
        rest=full&~(Y|N)
        sy=rest if N.bit_count()==24 else 0
        sn=rest if Y.bit_count()==24 else 0
        score=collections.Counter()
        pending=False
        for p,n in cl:
            if p&Y or n&N:continue
            pending=True
            r=(p|n)&rest
            if not r:return False
            if r&(r-1)==0:
                if r&p:sy|=r
                else:sn|=r
            elif not (sy or sn):
                weight=max(1,32>>(r.bit_count()-2))
                while r:
                    x=r&-r;r-=x
                    score[x]+=weight
        if not pending:return True
        if not (sy or sn):break
        Y|=sy;N|=sn
    best=max(score,key=score.get)
    return check(Y|best,N) or check(Y,N|best)
assert check(0,fixed) is False
print('compact common separator impossible, proof tree states:',calls)

from rotation import rotation
def disconnected(E,n,endpoints,ban):
    u,v=endpoints
    N={i:set()for i in range(n)if i not in ban}
    for a,b in E:
        if a in N and b in N:
            N[a].add(b);N[b].add(a)
    S={u};Q=[u]
    for x in Q:
        for y in N[x]-S:
            S.add(y);Q.append(y)
    return v not in S

R=json.loads(Path(__file__).with_name('frames.json').read_text())
for q in R['hinges']:
    P=[set(map(tuple,p))for p in q['pages']]
    assert not P[0]&P[1] and P[0]|P[1]==set(F)
    for h,e0 in enumerate(P):rotation(q['rot'][h],e0)
    assert q['hinge']==[6,7]
    assert all(disconnected(P[0],10,g,{6,7})for g in [(2,3),(4,5)])
    assert disconnected(P[0],10,(0,1),{6,9})
    print('native three-gap frame with real two-site cut per gap',list(map(len,P)))

for q in R['matching']:
    P=[set(map(tuple,p))for p in q['pages']]
    holes=set(map(tuple,q['holes']))
    assert holes=={(2*i,2*i+1)for i in range(q['matches'])}
    assert not P[0]&P[1] and P[0]|P[1]==K(range(11))-holes
    for h,e0 in enumerate(P):rotation(q['rot'][h],e0)
    print('native eleven-site frame, any nine-word needs at least two hot gaps',len(holes),list(map(len,P)))
Z=json.loads(Path(__file__).with_name('targets.json').read_text())
def pentagon_join(E,C,D):
    core={e(x,y)for x,y in product(C,D)}|K(C)
    inside=E&K(D)
    return E==core|inside and len(inside)==5 and all(sum(u in f for f in inside)==2 for u in D)
for A in Z['A']:
    E=set(map(tuple,A['edges']));Y=A['root'];V=set(range(10))
    assert A['n']==43 and len(E)==244 and E&K(V)==set(F)
    assert Y not in set(range(6))
    assert len(A['banks'])==2
    for D,g in zip(A['banks'],[(2,3),(4,5)]):
        M={int(k):v for k,v in D['map'].items()}
        a,b=[M[u]for u in (5,13)]
        assert e(a,b)==g and M[11]==M[12]==Y
        p=[M[u]for u in range(11)if u!=5];C=set(p[:5]);H=set(p[5:])
        assert len(C|H)==10 and not (C|H)&V
        assert pentagon_join(E&K(C|H),C,H)
        assert all(e(u,Y)in E and (e(u,a)in E or e(u,b)in E)for u in C|H)
        assert {e(a,Y),e(b,Y)}<=E and e(a,b)not in E
        # The frame is shared at the root and this one gap. The
        # identified private subgraph contains the 12/61 local graph.
    print('exact separator exclusion applies to archived A target',A['n'],len(E))

D=Z['B'];F0=D['frame'];B=set(map(tuple,D['body']));V=set(range(D['n']));E=set(map(tuple,D['edges']))
L=[set(map(tuple,p))for p in F0['pages']]
assert L[0]|L[1]==set(F) and not L[0]&L[1]
for r,p in zip(F0['rot'],L):rotation(r,p)
assert B==(K(range(8))-{(0,1)})|K(range(8,15))|{(0,8)}|{(1,u)for u in range(9,15)}
assert all(D['body8'][u]!=D['body8'][v]for u,v in B) and len(set(D['body8']))==8
# K8 minus its edge forces agreement in seven colours; the right K7
# then cannot avoid that hue, which proves the body needs eight.
root=6;S=set(range(10));U=set(F)
for k,A in enumerate(D['banks']):
    M={int(k):v for k,v in A['map'].items()}
    assert set(M)==set(range(15)) and len(set(M.values()))==15
    q=A['support'];a,b=A['pair']
    assert (a,b)==[(2,3),(4,5),(0,1)][k] and q==[7,7,9][k]
    assert set(M.values())&S=={q}
    assert disconnected(L[0],10,(a,b),{root,q})
    S.update(M.values())
    U|={e(M[x],M[y])for x,y in B}|{e(root,u)for u in M.values()}
    for u in set(M.values())-{q}:
        G={e(u,x)for x in [a,b]}&E
        assert len(G)==1
        U|=G
    assert {e(a,root),e(b,root),e(a,q),e(b,q),e(root,q)}<=U
assert S==V and U==E and D['n']==52 and len(E)==291
word=D['word']
assert len(word)==D['n'] and len(set(word))==10 and all(word[u]!=word[v]for u,v in E)
adj={u:{v for v in V if e(u,v)in E}for u in V}
def has(S,k):
    S=set(S)
    while len(S)>=k:
        a=min(S);S.remove(a)
        if k==1 or has(S&adj[a],k-1):return True
    return False
assert not has(V,9)
print('sparse two-anchor-bank control: exact ten',D['n'],len(E))

# Reuse the existing Agent B Hajós receipt logic for the pinned 29/134 donor.
edge=e
def edges(L):return {e(*f) for f in L}
clique=K
def project(F,m):return {e(m.get(u,u),m.get(v,v)) for u,v in F}
def planar(n,E,R):
    assert len(R)==n
    rotation(R,E)
def proper(E,w,n,k):
    assert len(w)==n and set(w)<=set(range(k))
    assert all(w[u]!=w[v] for u,v in E)
def compact(E):
    V=set(range(11))
    D=clique(V)-E
    T={u for f in D for u in f}
    assert len(T)==len(D)==5 and all(sum(u in f for f in D)==2 for u in T)
    # A simple 2-regular graph on five labels is C5. The complement
    # is again C5, joined here to six universal vertices. Rank is nine.

def component(E,r):
    Q=[r]
    S={r}
    for u in Q:
        for x,y in E:
            v=y if x==u else x if y==u else None
            if v is not None and v not in S:
                Q.append(v)
                S.add(v)
    return S

def donor(d):
    P=list(map(edges,d['base_pages']))
    compact(P[0]|P[1])
    V=set(range(11))
    panels=[V.copy()]
    for s in d['steps']:
        old=edge(*s['old_edge'])
        j=s['active_sheet']
        assert old in P[j] and old not in P[1-j]
        m=dict(s['new_map'])
        n=s['local_order']
        assert set(m)==set(range(n)) and len(set(m.values()))==n
        a,b=s['local_gap']
        gap=edge(a,b)
        Q=list(map(edges,s['local_pages']))
        assert not Q[0]&Q[1] and gap not in Q[0]|Q[1]
        if n==9:
            assert (Q[0]|Q[1]|{gap})==clique(range(9))
            assert len(set(s['next_bridge']))==2 and set(s['next_bridge']).isdisjoint(gap)
            f=edge(*s['next_bridge'])
            assert f in Q[0] and f[1] not in component(Q[0]-{f},f[0])
        else:
            assert n==11 and s['next_bridge'] is None
            compact(Q[0]|Q[1]|{gap})
        W=set(m.values())
        u,=W&V
        assert u in old and u in (m[a],m[b])
        v,=set(old)-{u}
        z,={m[a],m[b]}-{u}
        assert v not in W and edge(v,z)==edge(*s['bridge'])
        P[j].remove(old)
        assert v not in component(P[j],u)
        P=[P[i]|project(Q[i^s['phase']],m) for i in (0,1)]
        P[j].add(edge(v,z))
        V.update(W)
        panels.append(W)
        # Below nine hues, the missing old edge and missing new gap
        # must both have equal ends. The two equalities share u; the
        # new proper edge v-z contradicts the resulting equality.
    E=P[0]|P[1]
    n=d['n']
    assert n==29 and len(E)==134 and not P[0]&P[1] and V==set(range(n))
    assert P==[edges(d['edges_part1']),edges(d['edges_part2'])]
    for L,R in zip(P,d['rotations'],strict=True):planar(n,L,R)
    assert list(map(set,d['panels']))==panels
    assert all(not clique(t)<=E for A in panels for t in combinations(A,8))
    # The only edge newly connecting two non-shared parts of a splice
    # cannot belong to a triangle across the splice: neither end is
    # adjacent to u, and no other cross edge exists. Every K8 would
    # have to be contained in a panel, so none survives.
    k=set(d['actual_K7'])
    assert len(k)==7 and clique(k)<=E
    proper(E,d['colouring9'],n,9)
    print(n,len(E),list(map(len,P)),'exact rank nine, clique number seven')
    return E


# The disjoint final K7 does not use either selected old body site in
# the first two 52/291 banks, so the same root-only obstruction applies.
for A in D['banks'][:2]:
    M={int(k):v for k,v in A['map'].items()};U={M[i] for i in range(8,15)}
    a,b=A['pair'];assert len(U)==7 and U.isdisjoint(range(10))
    assert K(U)<=E and all(e(v,6) in E and (e(v,a) in E or e(v,b) in E) for v in U)
# K9 is not biplanar: an exhaustive or published classification is not
# needed here if K9 is taken as the standard known thickness-three graph.
print('52/291 has the same root-only obstruction via private K7s')

Q=donor(json.loads(Path(__file__).with_name('donor.json').read_text()))
D=json.loads(Path(__file__).with_name('rank9-target.json').read_text())
E=edges(D['edges']);n=D['n'];V=set(range(n));U=set(F);seen=set(range(10))
L=edges(R['hinges'][0]['pages'][0])
for i,A in enumerate(D['banks']):
    a,b=A['pair'];w,s=A['sites'];M={int(k):v for k,v in A['map'].items()}
    assert (a,b)==[(2,3),(4,5),(0,1)][i] and (w,s)==[(6,7),(6,7),(6,9)][i]
    W=set(M.values());assert set(M)==set(range(29)) and len(W)==29 and W&seen=={w,s}
    seen|=W;assert disconnected(L,10,(a,b),{w,s})
    H=project(Q,M);assert H&U=={e(w,s)};U|=H
    for v in W:
        G={e(v,a),e(v,b)}&E
        assert len(G)==(2 if v in (w,s) else 1)
        U|=G
assert seen==V and U==E and n==91 and len(E)==522
proper(E,D['word'],n,10)
adj={u:{v for v in V if e(u,v) in E} for u in V}
assert not has(V,9)
print('three real edge-overlap ranks: exact ten, no K9, split unverified',n,len(E))
