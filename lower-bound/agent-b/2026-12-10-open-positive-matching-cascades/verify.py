"""Replay native positive OR2 transfer with or without a real shared mark."""
import json
from pathlib import Path
from itertools import combinations
from rotation import rotation,e

def load(p):return json.loads(Path(__file__).with_name(p).read_bytes())
def sets(z):
    A=[set(map(tuple,q))for q in z['pages']]
    assert len(A)==2 and not A[0]&A[1]
    for E,R,Q in zip(A,z['rot'],z['pages'],strict=True):
        assert len(R)==z['n'] and len(E)==len(Q)
        rotation(R,E)
    return A
def state(w,P):return sum((w[u]==w[v])<<i for i,(u,v) in enumerate(P))
def word(w,E,n):
    assert len(w)==n and all(type(c)is int and 0<=c<9 for c in w)
    assert all(w[u]!=w[v] for u,v in E)

Z=load('three-site-cap-words.json')
for source,n,counts in [('free-cascade.json',65,[169,138]),('grounded-cascade.json',59,[163,138])]:
    D=load(source); C=D['crown'];H=D['cap']; M=D.get('mark')
    A=sets(H);E=A[0]|A[1];P=H['flags']
    r,t,l=(H[k]for k in ('root','well','leaf'))
    assert H['n']==11 and len(E)==43 and [r,l]==P[2]
    assert E==set(combinations(range(10),2))-{e(*p)for p in [P[0],P[1],(r,t)]}|{e(t,l)}
    assert len({u for p in [P[0],P[1],(r,t)]for u in p})==6
    # At least one omitted pair in the ten-site body must agree.
    # If r=l, then the real edge (t,l) makes the omitted (r,t) cold,
    # so one of the other two omissions must agree.
    assert {int(k)for k in H['words']}=={0,1,2,3,5,6,7}
    for k,w in H['words'].items():
        word(w,E,H['n']);assert int(k)==state(w,P)
    assert set(Z)==set(H['words'])
    for k,w in Z.items():
        word(w,E,H['n']);assert int(k)==state(w,P)
        assert w[5]!=w[r] and w[5]!=w[l]

    B=[set(map(tuple,q))for q in D['crown_pages']] if M is not None else sets(C)
    assert not B[0]&B[1] and C['n']==11
    gaps=[tuple(p)for p in C['ports']]
    assert set(gaps)=={e(u,(u+1)%6)for u in range(6)}
    U=set(combinations(range(11),2))-set(gaps)
    assert B[0]|B[1]==U
    if M is not None:assert M==6 and all(e(M,u)in U for u in range(11)if u!=M)
    masks=set()
    for i in range(64):
        V=[u for j,e0 in enumerate(gaps)if i>>j&1 for u in e0]
        if len(set(V))==len(V) and len(V)>=4:masks.add(i)
    assert set(map(int,C['words']))==masks and len(masks)==11
    for i,w in C['words'].items():
        word(w,U,11);assert int(i)==state(w,gaps)

    seen=set(range(11));flags=[]; maps=[]
    for p,d in zip(gaps,D['maps'],strict=True):
        m={int(k):v for k,v in d.items()};maps.append(m)
        shared=set(p)
        if M is not None:
            shared.add(M);assert m[5]==M
        assert set(m)==set(range(11)) and len(set(m.values()))==11
        assert set(m.values())&seen==shared and e(m[r],m[l])==p
        seen.update(m.values())
        flags.extend([[m[u],m[v]]for u,v in P[:2]])
        for h in range(2):B[h]|={e(m[u],m[v])for u,v in A[h]}
    assert B==sets(D) and list(map(len,B))==counts
    assert seen==set(range(n)) and n==D['n'] and flags==D['flags']
    E=B[0]|B[1];valid=0
    for mask in range(1<<12):
        active=sum(bool(mask>>(2*i)&3)<<i for i in range(6))
        c=next((q for q in sorted(masks)if q&active==q),None)
        if c is None:continue
        # Necessity above: the at-least-two crown matching can use only
        # active cap positions. Build and verify sufficiency for every mask.
        old=C['words'][str(c)];w=old+[-1]*(n-11)
        for i,m in enumerate(maps):
            local=(mask>>(2*i)&3)+4*(c>>i&1)
            a=(Z if M is not None else H['words'])[str(local)]
            T={a[u]:old[m[u]]for u in ((r,l,5)if M is not None else(r,l))}
            assert len(T)==len(set(T.values()))
            T.update(zip(sorted(set(range(9))-T.keys()),sorted(set(range(9))-set(T.values())),strict=True))
            for u,v in m.items():
                assert w[v]in(-1,T[a[u]])
                w[v]=T[a[u]]
        word(w,E,n);assert state(w,flags)==mask;valid+=1
    assert valid==4023
    print(n,len(E),'grounded',M,'exact twelve-flag modes',valid)

# Two K6 banks interact through five required equal-colour pairs, not five
# arbitrary edges: colour classes cross the banks in a matching.
from base64 import b64decode
from gzip import decompress
from itertools import permutations, product
D=json.loads(decompress(b64decode(Path(__file__).with_name('two-named-banks.json.gz.b64').read_bytes())))
H=D['cap'];A=sets(H);F=A[0]|A[1];port=H['flags'];r,t,l=(H[k]for k in ('root','well','leaf'))
assert F==set(combinations(range(10),2))-{e(*p)for p in [port[0],port[1],(r,t)]}|{e(t,l)}
assert len({u for p in [port[0],port[1],(r,t)]for u in p})==6
assert set(map(int,H['words']))=={0,1,2,3,5,6,7}
for k,w in H['words'].items():
    word(w,F,11);assert state(w,port)==int(k)
for k,w in Z.items():
    word(w,F,11);assert state(w,port)==int(k) and w[5]!=w[r] and w[5]!=w[l]
Q=[set(map(tuple,L))for L in D['bank']]
assert len(Q)==2 and Q[0]|Q[1]==set(combinations(range(8),2))
for p,rot in zip(Q,D['bank_rot'],strict=True):
    assert len(rot)==8
    rotation(rot,p)
marks=D['marks'];rows=D['rows'];cols=D['cols'];ground=set(D['grounded'])
assert marks==[0,1] and rows==list(range(2,8)) and cols==list(range(8,14))
assert ground==set(rows)-{7}
bank_clone=lambda u:u if u<2 else u+6
expect={e(a,b)for side in (marks+rows,marks+cols)for a,b in combinations(side,2)}
P=[B|{e(bank_clone(a),bank_clone(b))for a,b in B}for B in Q]
assert P[0]|P[1]==expect and len(expect)==55
assert P==[set(map(tuple,p))for p in D['projection']]
maps=[];seen=set(range(14));needed=[]
for (u,v),G in zip(product(rows,cols),D['caps'],strict=True):
    M={int(i):j for i,j in G.items()};maps.append(M)
    shared={u,v}
    if u in ground:
        reserve=0 if u<=4 else 1
        assert M[5]==reserve
        shared.add(reserve)
    assert set(M)==set(range(11)) and len(set(M.values()))==11
    assert set(M.values())&seen==shared and M[r]==u and M[l]==v
    seen.update(M.values());needed.append([[M[a],M[b]]for a,b in port[:2]])
    for h in range(2):P[h]|={e(M[a],M[b])for a,b in A[h]}
assert P[0]&P[1]==set(map(tuple,D['both']))
P[1]-=P[0]
assert P==sets(D) and list(map(len,P))==[865,708]
assert D['n']==308 and seen==set(range(308)) and needed==D['flags']
E=P[0]|P[1]
counter=0
for k in (5,6):
    for L0 in combinations(rows,k):
        for L1 in permutations(cols,k):
            match=set(zip(L0,L1,strict=True))
            w=list(range(14))+[-1]*(308-14)
            for a,b in match:w[b]=a
            rename={j:i for i,j in enumerate(sorted(set(w[:14])))}
            assert len(rename)==14-k<=9
            old=[rename[j]for j in w[:14]];w[:14]=old
            for i,((a,b),M) in enumerate(zip(product(rows,cols),maps,strict=True)):
                key=4+(1+(counter+i)%2) if (a,b)in match else 0
                C=(Z if a in ground else H['words'])[str(key)]
                T={C[u]:old[M[u]]for u in ((r,l,5)if a in ground else(r,l))}
                assert len(T)==len(set(T.values()))
                T.update(zip(sorted(set(range(9))-T.keys()),sorted(set(range(9))-set(T.values())),strict=True))
                for u,v in M.items():
                    assert w[v]in(-1,T[C[u]])
                    w[v]=T[C[u]]
                assert state(w,needed[i])==key%4
            word(w,E,D['n']);counter+=1
assert counter==5040
print('308/1573: two real reserve hues and 5040 matched-row-positive words, matching minimum five')
