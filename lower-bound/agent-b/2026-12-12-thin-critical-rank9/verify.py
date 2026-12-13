from itertools import combinations,product
from pathlib import Path
import json
from rotation_replay import edge,verify_pages
D=Path(__file__).parent
a=json.loads((D/'certificate.json').read_text())
K=lambda X:set(combinations(sorted(X),2))
J=lambda X,Y:{edge(x,y)for x,y in product(X,Y)}
C=lambda W:{edge(x,y)for x,y in zip(W,W[1:]+W[:1])}
def cliques(U,F,k):
    A={u:{x for x in U-{u}if edge(u,x)in F}for u in U}
    def go(L,S):
        if len(S)==k:yield set(S);return
        for j,u in enumerate(L):
            if len(L)-j<k-len(S):break
            yield from go([x for x in L[j+1:]if x in A[u]],S+[u])
    return list(go(sorted(U),[]))
seed=a['seed'];U0=set(range(11));v=seed['apex'];h0=seed['hinge'];H=set(range(6));R=[6,7,8,9,10]
P0=[set(map(tuple,Q))for Q in seed['pages']]
assert seed['vertices']==sorted(U0) and v in H and h0 in H-{v}
assert not P0[0]&P0[1] and P0[0]|P0[1]==K(H)|J(H,R)|C(R)
def through(Q,U,h):
    F=(Q[0]|Q[1])&K(U-{v})
    B=cliques(U-{v},F,7)
    assert B and all(h in T and all(any(edge(h,x)in L for x in T-{h})for L in Q)for T in B)
for data in a['donors']:
    U=U0.copy();P=[Z.copy()for Z in P0];h=h0
    assert data['apex']==v
    for j,t in enumerate(data['steps']):
        through(P,U,h)
        assert t['prior_hinge']==h
        x,y=t['split'];W=set(t['block']);Q=[set(map(tuple,Z))for Z in t['block_pages']]
        assert x==h and y not in U and W&U=={v,h} and y in W
        assert not Q[0]&Q[1] and edge(v,x)in Q[0] and edge(v,y)in Q[1]
        assert edge(v,h)in P[t['prior_owned']]
        Z=[{edge(y if b==h and i else b,y if c==h and i else c)for b,c in P[i]}for i in (0,1)]
        assert (Z[0]|Z[1])&(Q[0]|Q[1])=={edge(v,(x,y)[t['prior_owned']])}
        P=[Z[i]|Q[i]for i in (0,1)];U|=W
        assert not P[0]&P[1] and J({v},U-{v})<=P[0]|P[1]
        if t['cap']:
            A=t['cap'];M={int(k):v for k,v in A['label_map'].items()};T=set(A['hub']);R0=A['rim'];f=edge(*A['ends'])
            assert set(M)==set(range(11)) and len(W)==11 and set(M.values())==W
            assert set(A['ends'])<=T and M[A['apex']]==v and {M[k]for k in A['ends']}=={x,y}
            assert Q[0]|Q[1]=={edge(M[b],M[c0])for b,c0 in (K(T)|J(T,R0)|C(R0))-{f}}
            assert j==len(data['steps'])-1 and data['hinge'] is None
            assert not cliques(U-{v},(P[0]|P[1])&K(U-{v}),7)
        else:
            assert len(W)==9 and Q[0]|Q[1]==K(W)-{edge(x,y)}
            h=t['new_hinge'];assert h in W-{x,y,v}
            through(P,U,h)
    assert len(U)==data['n'] and U==set(data['vertices']) and sorted(U)==list(range(len(U)))
    assert P==[set(map(tuple,Q))for Q in data['pages']]
    verify_pages(data)
    w=data['word9'];assert len(w)==len(U) and set(w)==set(range(9))
    assert all(w[x]!=w[y]for Q in P for x,y in Q)
    print(f"{len(U)}/{sum(map(len,P))}:", "K8-free universal rank-nine donor" if data['steps'][-1]['cap'] else "open-hinge universal rank-nine donor")

for n in (34,41,48):
    t=next(r for r in a['donors']if r['n']==n)
    F={tuple(f)for Q in t['pages']for f in Q}
    W=json.loads((D/f'critical-rank9-{n}.json').read_text())
    assert len(W)==len(F) and {tuple(e)for e,_ in W}==F
    for e,w in W:
        assert len(w)==n and set(w)<=set('01234567') and w[e[0]]==w[e[1]]
        assert all(w[x]!=w[y]for x,y in F-{tuple(e)})
    print(n,'all edge deletions have proper eight-words')

def join_replay(rec):
    n1,n2=rec['nodes']
    A,B=[next(t for t in a['donors']if t['n']==n)for n in (n1,n2)]
    P,Q=([set(map(tuple,L))for L in z['pages']]for z in (A,B))
    x,y=rec['join'];u,v0=A['apex'],B['apex'];e1,e2=edge(u,x),edge(v0,y)
    h0=int(e1 not in P[0]);h1=int(e2 not in Q[0])
    assert [set(e)for e in rec['removed']]==[set(e1),set(e2)] and rec['owner']==h0
    M={int(k):v for k,v in rec['map_other'].items()}
    assert set(M)==set(range(n2)) and set(M.values())&set(range(n1))=={x} and M[y]==x
    assert len(set(M.values()))==n2 and set(M.values())|set(range(n1))==set(range(rec['n']))
    F=[(P[i]-{e1})|{edge(M[k],M[l])for k,l in Q[i^h0^h1]-{e2}}|({edge(u,M[v0])}if i==h0 else set())for i in (0,1)]
    assert F==verify_pages(rec)
    U=set(range(rec['n']));L=F[0]|F[1];w=rec['word9']
    assert not cliques(U,L,8) and all(not J({x},U-{x})<=L for x in U)
    assert len(w)==len(U) and set(w)==set(range(9)) and all(w[i]!=w[j]for i,j in L)
    print(f"{len(U)}/{len(L)}: K8-free, no universal vertex, two native Hajós layers")
for rec in json.loads((D/'rank9-no-universal-splices.json').read_text()):join_replay(rec)
