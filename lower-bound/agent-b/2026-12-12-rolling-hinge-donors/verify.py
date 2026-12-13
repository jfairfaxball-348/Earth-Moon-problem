from itertools import combinations,product
from pathlib import Path
import json
from rotation_replay import edge,verify_pages
R=Path(__file__).parent
d=json.loads((R/'certificate.json').read_text())
K=lambda X:set(combinations(sorted(X),2))
J=lambda X,Y:{edge(a,b)for a,b in product(X,Y)}
C=lambda W:{edge(a,b)for a,b in zip(W,W[1:]+W[:1])}
S=d['seed']; H=set(range(5));rim=list(range(6,11));U0=H|set(rim)
P0=[set(map(tuple,Q))for Q in S['pages']]
assert set(S['vertices'])==U0 and P0[0]|P0[1]==K(H)|J(H,rim)|C(rim) and not P0[0]&P0[1]
def cliques(U,E,k):
    adj={u:{x for x in U-{u} if edge(u,x)in E}for u in U}
    def extend(L,Q):
        if len(Q)==k:yield set(Q);return
        rem=k-len(Q)
        for j,x in enumerate(L):
            if len(L)-j<rem:break
            yield from extend([y for y in L[j+1:]if y in adj[x]],Q+[x])
    return list(extend(sorted(U),[]))
def connected(U,E,a,b):
    S={a};R=[a]
    for x in R:
        for z in U-S:
            if edge(x,z)in E:S.add(z);R.append(z)
    return b in S
def all_through(Q,U,h):
    K7=cliques(U,Q[0]|Q[1],7)
    assert K7 and all(h in A and all(any(edge(h,u)in Z for u in A-{h})for Z in Q)for A in K7)
for t in d['samples']:
    U=U0.copy();Q=[Z.copy()for Z in P0];h=S['hinge'];all_through(Q,U,h)
    for i,op in enumerate(t['steps']):
        assert op['prior_hinge']==h
        x,y=op['split'];W=set(op['new_block']);assert x==h and W&U=={h} and y in W-U
        q=[set(map(tuple,Z))for Z in op['new_pages']]
        assert not q[0]&q[1]
        Q=[{edge(y if a==h and j else a,y if b==h and j else b)for a,b in Q[j]}|q[j]for j in (0,1)]
        U|=W
        if op.get('new_nonclique'):
            assert len(W)==10 and i==len(t['steps'])-1
            M={int(a):b for a,b in op['cap_mapping'].items()}
            assert set(M)==U0 and set(M.values())==W
            e=tuple(sorted(op['raw_ends']));assert set(e)<=H and {M[z]for z in e}=={x,y}
            assert q[0]|q[1]=={edge(M[a],M[b])for a,b in (P0[0]|P0[1])-{e}}
            assert not cliques(U,Q[0]|Q[1],7)
        else:
            h=op['new_hinge'];assert h in W-{x,y} and len(W)==8
            assert q[0]|q[1]==K(W)-{edge(x,y)}
            all_through(Q,U,h)
            if i==len(t['steps'])-1:
                assert any(not connected(W-{h},Z,x,y)for Z in q)
    assert U==set(t['vertices']) and len(U)==t['n'] and Q==[set(map(tuple,Z))for Z in t['pages']]
    rr={u:i for i,u in enumerate(sorted(U))}
    verify_pages(dict(n=len(U),pages=[[(rr[a],rr[b])for a,b in Z]for Z in Q],
                      rot=[[[rr[z]for z in x]for x in U0]for U0 in t['rot']]))
    w=dict(zip(sorted(U),t['word8']))
    assert set(w.values())==set(range(8)) and all(w[a]!=w[b]for Z in Q for a,b in Z)
    print(f"{len(U)}/{sum(map(len,Q))}:", "K7-free" if t['steps'][-1].get('new_nonclique') else "single rolling hinge with open last split")
