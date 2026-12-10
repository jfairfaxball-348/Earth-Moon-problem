"""Independent portable check of the exact chromatic claim; geometry is not certified."""
from itertools import combinations,product
from pathlib import Path
import json
def e(a,b):return tuple(sorted((a,b)))
def K(V):return set(combinations(sorted(V),2))
def as_edges(q):return {tuple(f)for f in q}
def ore(k):
    S=list(range(8,15))
    return (K(range(8))-{(0,1)})|K(S)|{e(a,u)for a,L in [(0,S[:k]),(1,S[k:])]for u in L}
def lifts(H,m):
    return {e(m(a),m(b))for a,b in H}
def word(E,n,W):
    assert len(W)==n and set(W)==set(range(10))and all(W[a]!=W[b]for a,b in E)
def independent_clique_bound(E,n):
    # Enumerate every actual candidate clique by independent ordered extension.
    A={i:{j for j in range(i+1,n)if (i,j)in E}for i in range(n)}
    def recurse(S,k):
        if not k:return True
        if len(S)<k:return False
        return any(recurse(S&A[v],k-1)for v in S)
    assert recurse(set(range(n)),8) and not recurse(set(range(n)),9)
def partitions(n,i=(0,)):
    if len(i)==n:yield i;return
    for k in range(max(i)+2):yield from partitions(n,i+(k,))
def projected():
    P=Path(__file__).with_name('certificate.json')
    d=json.loads(P.read_text());A=d['resident'];B=d['dual']
    h1=ore(5);h2=ore(2)
    assert as_edges(A['body'])==h1 and as_edges(B['body'])==h2
    # Each Ore body requires eight. In seven colours K8-e forces its
    # deleted endpoints equal, so the opposite K7 must avoid that hue.
    for H in (h1,h2):
        assert K(range(8))-{(0,1)}<=H and K(range(8,15))<=H
        assert all((0,u)in H or (1,u)in H for u in range(8,15))
    r={0,1,2,3,4};fan={(0,1),(1,2),(2,3),(0,4),(1,4),(2,4),(3,4)}
    S={e(25+i,j)for i in range(15)for j in A['roles'][str(i)]}
    assert as_edges(A['shared_N'])==S|lifts(h1,lambda i:25+i)
    assert fan<=as_edges(A['edges'])
    word(as_edges(A['edges']),40,A['word10'])
    F=as_edges(A['edges'])
    for Z,a,b,c in [(set(range(5,15)),2,1,3),(set(range(15,25)),4,0,3)]:
        H=F&K(Z)
        X={u for u in Z if sum(u in z for z in H)==9};Y=Z-X
        assert len(X)==len(Y)==5 and K(X)<=H
        assert {e(u,v)for u,v in product(X,Y)}<=H
        cycle={v:{u for u in Y-{v}if e(u,v)in H}for v in Y}
        root=min(Y);todo=[root];seen={root}
        for v in todo:
            for u in cycle[v]-seen:seen.add(u);todo.append(u)
        assert seen==Y and all(len(v)==2 for v in cycle.values())
        assert e(a,b)in F and e(a,c)in F and all(e(a,u)in F and (e(b,u)in F or e(c,u)in F)for u in Z)
    independent_clique_bound(as_edges(A['edges']),40)
    reserve=A['reserve_clique'];copies=A['copies'];assert len(reserve)==4 and len(copies)==2
    assert K(reserve+copies)<=as_edges(A['shared_N'])
    assert all(e(u,v)in S for u,v in product(reserve,r))
    assert all(e(u,v)in S for u,v in product(copies,{0,1,2,3}))
    assert all(1 in A['roles'][str(i)]and {0,2}&set(A['roles'][str(i)])for i in range(15))
    low=set(B['low']);x,y,z,a=B['digits'];assert [x,y,z,a]==[0,1,3,2]
    E2=fan|lifts(h2,lambda i:5+i)|{e(i+5,v)for i in range(15)for v in ({a,x,y}if i in low else {a,z})}
    assert as_edges(B['edges'])==E2
    f=lambda v:v if v<5 else v-20
    g=lambda v:v if v<5 else v+15
    E=fan|lifts(as_edges(A['shared_N']),f)|lifts(E2,g)
    assert as_edges(d['edges'])==E and d['n']==35 and len(E)==195
    independent_clique_bound(E,35);word(E,35,d['word10'])
    # Any rim mode, normalised by first occurrence.  If 0=2 the
    # resident excludes two colours from its rank-eight body.  If
    # 0=3 or 1=3 the dual body excludes colours at 2 and 3.  If none,
    # all five differ; the reserve clique uses all four spare colours,
    # so adjacent copies must both take the old hub colour (4).
    for w in partitions(5):
        if any(w[u]==w[v]for u,v in fan):continue
        if w[0]==w[2]:assert w[1]!=w[0]
        elif w[0]==w[3]or w[1]==w[3]:assert w[2]!=w[3]
        else:assert len(set(w))==5
    # For the two low-role vertices, both are needed to reach the
    # left K7s and opposite K7 without a K9. In this labelled graph
    # they are actually nonadjacent. Resident is saturated on 20.
    L=set(range(20));assert len(E&K(L))==108
    D0=set(range(20,35));assert len(E-(E&K(L)))==87
    assert all((4,v)not in E for v in D0)
    X0={v for v in D0 if (0,v)in E};X1={v for v in D0 if (1,v)in E}
    assert len(X0)==2 and X0==X1 and tuple(sorted(X0))not in E
    for R in d['repairs']:
        Y=(E-as_edges(R['drop']))|as_edges(R['added'])
        assert Y==as_edges(R['edges']) and len(Y)==197
        assert any(4 in f for f in as_edges(R['added']))
        independent_clique_bound(Y,35);word(Y,35,R['word10'])
    print('Verified exact-ten K9-free 40/228 and 35/195 colour certificates. 35/195 geometrically excluded by the documented component argument; repaired 35/197 variants UNKNOWN.')
def parity_target():
    p=Path(__file__).with_name('parity_target.json')
    z=json.loads(p.read_text());D=z['cap'];L=as_edges(D['edges'])
    r=set(range(5));fan={(0,1),(1,2),(2,3),(0,4),(1,4),(2,4),(3,4)}
    H=K(range(5))|{(5,6),(6,7),(7,8)}|{(j,k)for j,k in product(range(5),range(5,9))}
    assert as_edges(D['body'])==H
    a,d=D['common'];b,c=D['repeat']
    assert a==1 and d==3 and set((b,c))=={0,2}
    assert L==fan|lifts(H,lambda x:x+5)|{e(x+5,v)for x in range(9)for v in (a,d,b if x in (6,7)else c)}
    assert len(L)==67
    W0=as_edges(z['edges'])
    Rest={tuple(f)for p in z['old_owned']for f in p}
    assert W0==Rest|lifts(L,lambda x:x if x<5 else x+20)
    assert z['n']==34 and len(W0)==187
    # Two inherited rank-eight nonclique gates.
    for J,x,y,v in [(set(range(5,15)),2,1,3),(set(range(15,25)),4,0,3)]:
        Q=W0&K(J);C={u for u in J if sum(u in f for f in Q)==9};cy=J-C
        assert len(C)==5 and K(C)<=Q and {e(q,u)for q,u in product(C,cy)}<=Q
        R={v0:{u for u in cy-{v0}if e(u,v0)in Q}for v0 in cy}
        assert all(len(w)==2 for w in R.values())
        t=[min(cy)];seen=set(t)
        for q in t:
            for u in R[q]-seen:seen.add(u);t.append(u)
        assert seen==cy
        assert e(x,y)in W0 and e(x,v)in W0
        assert all(e(j,x)in W0 and (e(j,y)in W0 or e(j,v)in W0)for j in J)
    # The lost mode with 0=2 excludes three distinct hues at a,d,b
    # from the rank-seven body. Remaining all-five mode forces all seven
    # colours except a,d on this body. c cannot occur on the K5, nor
    # on either alternating class of the P4 (each has one c-contact).
    for w in partitions(5):
        if any(w[x]==w[y]for x,y in fan):continue
        if w[1]==w[3]or w[0]==w[3]:continue
        if w[0]==w[2]:assert len({w[a],w[d],w[b]})==3
        else:assert len(set(w))==5
    word(W0,34,z['word10']);independent_clique_bound(W0,34)
    print('Verified exact-ten K9-free 34/187 path parity certificate. Geometry UNKNOWN.')
if __name__=='__main__':
    projected()
    parity_target()
