"""Independent replay: three split stars and exact quiet NAND fan-in."""
from itertools import combinations,product
from pathlib import Path
import json

def e(a,b):return tuple(sorted((a,b)))
def clique(V):return set(combinations(sorted(V),2))
def edges(v):return set(map(tuple,v))
def globe(rot,E):
    n=len(rot)
    D={(u,v)for u,row in enumerate(rot)for v in row}
    assert len(D)==sum(map(len,rot))
    assert all(0<=v<n and u!=v and (v,u) in D for u,v in D)
    assert {e(u,v)for u,v in D}==E
    unused=set(range(n))
    while unused:
        s=min(unused);Q=[s];V={s}
        for u in Q:
            for v in rot[u]:
                if v not in V:V.add(v);Q.append(v)
        unused-=V
        A={(u,v)for u in V for v in rot[u]}
        m=len(A)//2;f=int(not A)
        while A:
            d=u,v=min(A)
            while (u,v)in A:
                A.remove((u,v))
                u,v=v,rot[v][(rot[v].index(u)+1)%len(rot[v])]
            assert (u,v)==d
            f+=1
        assert len(V)-m+f==2

Z=json.loads(Path(__file__).with_name('certificate.json').read_text())
def m0(m):return {int(u):v for u,v in m.items()}
def flags(T,w):return sum((w[u]==w[v])<<j for j,(u,v) in enumerate(T))
def proper(V,E,w):
    return all(0<=w[u]<9 for u in V) and all(w[u]!=w[v]for u,v in E)
def mapped(P,m):return {e(m[u],m[v])for u,v in P}
def quant9(V,E):
    N={v:set()for v in V}
    for u,v in E:N[u].add(v);N[v].add(u)
    if any(u in a for u,a in N.items()):return False
    K=next(q for q in combinations(sorted(V),7)if clique(q)<=E)
    def solve(w,R):
        if not R:return True
        L={u:set(range(9))-{w[v]for v in N[u] if v in w}for u in R}
        u=min(R,key=lambda v:(len(L[v]),-len(N[v]&R),v))
        return any(solve(w|{u:c},R-{u})for c in L[u])
    return solve(dict(zip(K,range(7))),set(V)-set(K))

A=Z['target'];P0=list(map(edges,A['pages']));E0=P0[0]|P0[1];ports=A['ports'];n=A['n']
assert n==17 and sum(map(len,P0))==66 and not P0[0]&P0[1]
for p,q in zip(P0,A['rot']):globe(q,p)
assert len(ports)==6 and all(e(u,v)not in E0 for u,v in ports)
assert set(map(int,A['words']))==set(range(64))-{31}
for k,w in A['words'].items():
    assert flags(ports,w)==int(k) and len(w)==n and proper(range(n),E0,w)
m=dict(enumerate(range(n)))
for u,v in ports[:5]:
    x,y=m[u],m[v]; m={k:x if t==y else t for k,t in m.items()}
a,b=ports[-1]; assert m[a]!=m[b]
E= mapped(E0,m)|{e(m[a],m[b])}
assert not quant9(set(m.values()),E)
# The five positive flags therefore imply the sixth. Every other
# six-flag pattern has a proper complete word.

for j,(T,B) in enumerate(zip(Z['charts'],Z['banks'])):
    V=set(B['labels']); roots=B['roots']; x,*Y=roots;g=B['phase'];J=V-set(roots)
    D=list(map(edges,B['source_pages']));Q=list(map(edges,B['pages']))
    FB=D[0]|D[1];G=Q[0]|Q[1]
    assert not Q[0]&Q[1] and set(J)==set(range(11))
    apex=next(q for q in combinations(sorted(J),6)
              if clique(q)|{e(a,b)for a,b in product(q,J-set(q))}<=FB)
    rim=J-set(apex);C=FB&clique(rim)
    # A 2-regular simple graph on five vertices is a pentagon.
    assert len(C)==5 and all(sum(v in z for z in C)==2 for v in rim)
    assert len(FB)==50
    assert all(D[h]<=Q[h] for h in (0,1))
    N={u:{v for v in J if e(u,v)in G}for u in roots}
    assert set.union(*N.values())==J and sum(map(len,N.values()))==11
    assert 0<max(map(len,N.values()))<8 and all(N.values())
    assert all(Q[h]-D[h]=={e(u,v)for u in ([x]if h==g else Y)for v in N[u]}for h in (0,1))
    # Each donor vertex can be singleton in a nine-colouring:
    # a clique vertex always is; for a pentagon vertex delete it,
    # alternate two hues along the resulting path, and use a third
    # on the deleted vertex. Thus if any one leaf is cold select a
    # singleton site in its private neighbourhood for the centre hue.
    # All other cold leaves independently avoid at most seven hues.
    if j==0:
        for p,r in zip(Q,B['rot']):globe(r,p)
        assert set(B['words'])=={'001','010','011','012'}
        for k,w in B['words'].items():
            assert proper(V,G,w) and [w[u]for u in roots]==list(map(int,k))

    M=list(map(m0,T['maps']));L=m0(T['join']);t=len(M)
    assert (t,T['n'],list(map(len,T['pages'])))==[(2,44,[95,98]),(8,140,[293,296])][j]
    W=set(range(T['n']));P=list(map(edges,T['pages']))
    occupied=set()
    for i,q in enumerate(M):
        assert set(q)==set(range(n)) and len(set(q.values()))==n
        assert set(q.values())&occupied==({q[a]} if i else set())
        occupied.update(q.values())
    assert set(L)==V and len(set(L.values()))==len(V)
    assert set(L.values())&occupied=={L[u]for u in roots} and occupied|set(L.values())==W
    assert all(q[a]==L[x] and q[b]==L[y] for q,y in zip(M,Y))
    assert not P[0]&P[1]
    for h in (0,1):
        assert P[h]==set.union(mapped(Q[h^T['phase']],L),*(mapped(P0[h],q)for q in M))
        globe(T['rot'][h],P[h])
    assert T['ports']==[[q[u],q[v]]for q in M for u,v in ports[:5]]
    for h in (0,1):
        alive={u for f in P[h]for u in f}
        assert all(len(set(pair)&alive)==1 for pair in T['ports'])
    assert all(e(*pair)not in P[0]|P[1]for pair in T['ports'])
    def witness(mask):
        group=[(mask>>(5*i))&31 for i in range(t)]
        cold=next(i for i,v in enumerate(group)if v!=31)
        chosen=min(N[Y[cold]])
        H={u:c for c,u in enumerate(apex)}
        start=chosen if chosen in rim else min(rim)
        H[start]=8
        prev,u=None,start
        for k in range(4):
            v=min(v for v in rim if v!=prev and e(u,v)in C)
            H[v]=6+(k%2)
            prev,u=u,v
        centre=H[chosen]
        assert sum(c==centre for c in H.values())==1
        H[x]=centre
        for u,val in zip(Y,group):
            H[u]=centre if val==31 else min(set(range(9))-{centre}-{H[v]for v in N[u]})
        assert proper(V,G,H)
        w={L[u]:c for u,c in H.items()}
        for q,u,k in zip(M,Y,group):
            local=A['words'][str(63 if k==31 else k)]
            colours={local[a]:H[x],local[b]:H[u]}
            assert len(set(colours.values()))==len(colours)
            colours.update(zip(sorted(set(range(9))-colours.keys()),sorted(set(range(9))-set(colours.values()))))
            for v,c in enumerate(local):
                old=w.setdefault(q[v],colours[c])
                assert old==colours[c]
        assert set(w)==W and proper(W,P[0]|P[1],w) and flags(T['ports'],w)==mask
        return w
    full=(1<<(5*t))-1
    for k in (range(full) if t==2 else [0,*[full^(1<<i)for i in range(5*t)]]):
        witness(k)
    print(T['n'],'vertices;',5*t,'quiet flags;',2**(5*t)-1,'allowed patterns by exact factors')

    if j==0:
        # The opposite-isolate positive primitive transports each
        # input: if both fresh flags are cold then the old flag is hot.
        U=Z['lift'];S=U['source'];CP=list(map(edges,S['pages']));F=CP[0]|CP[1]
        assert S['n']==10 and len(S['ports'])==3
        assert F==clique(range(10))-{e(*q)for q in S['ports']}
        assert not CP[0]&CP[1]
        X=list(map(edges,U['pages']));nL=U['n'];assert nL==124 and list(map(len,X))==[305,308]
        cf=list(map(m0,U['maps']));olds=T['ports'];new=[];used=W.copy()
        for m,r in zip(cf,olds):
            assert [m[u]for u in S['ports'][0]]==r and set(m.values())&used==set(r)
            assert len(set(m.values()))==10
            used|=set(m.values())
            new.extend([[m[u],m[v]]for u,v in S['ports'][1:]])
        assert U['ports']==new and used==set(range(nL)) and not X[0]&X[1]
        for h in (0,1):
            assert X[h]==set.union(P[h],*(mapped(CP[h],m)for m in cf))
            globe(U['rot'][h],X[h])
        assert set(map(int,U['words']))==set(range(1,8))
        for k,w in U['words'].items():assert proper(range(10),F,w) and flags(S['ports'],w)==int(k)
        # Given any nonzero output word, put one input cold at a
        # tile whose outputs are not both cold. Take all other
        # inputs hot. Each C tile has a compatible independent word.
        def lift_witness(mask):
            wanted=[(mask>>(2*i))&3 for i in range(10)]
            cold=next(i for i,k in enumerate(wanted)if k)
            painted=witness(1023^(1<<cold))
            for i,(a0,b0) in enumerate(olds):
                w=U['words'][str((wanted[i]<<1)|int(i!=cold))]
                u,v=S['ports'][0]
                t0={w[u]:painted[a0],w[v]:painted[b0]}
                assert len(t0)==len(set(t0.values()))
                t0.update(zip(sorted(set(range(9))-t0.keys()),sorted(set(range(9))-set(t0.values()))))
                for u,c in enumerate(w):
                    old=painted.setdefault(cf[i][u],t0[c])
                    assert old==t0[c]
            assert set(painted)==used and proper(used,X[0]|X[1],painted) and flags(new,painted)==mask
        for k in [*[(1<<i)for i in range(20)],(1<<20)-1,0b100100]:
            lift_witness(k)
        print('124 vertices; opposite-isolate polarity lift; exact nonzero 20-output masks')
