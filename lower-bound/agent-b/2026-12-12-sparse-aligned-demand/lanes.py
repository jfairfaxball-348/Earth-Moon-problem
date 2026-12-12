"""Independently derive ownership clauses from actual graphs and paths."""
import itertools as I
def edge(a,b):
    assert a!=b
    return tuple(sorted((a,b)))

def clique(U):
    return set(I.combinations(sorted(U),2))

def is_kuratowski(F):
    H={}
    for a,b in F:
        H.setdefault(a,set()).add(b);H.setdefault(b,set()).add(a)
    if not H or any(len(X)<2 for X in H.values()):return False
    while any(len(x)==2 for x in H.values()):
        p=next(x for x in H if len(H[x])==2);a,b=H[p]
        H.pop(p);H[a].remove(p);H[b].remove(p)
        if b in H[a]:return False
        H[a].add(b);H[b].add(a)
    V=set(H)
    if len(H)==5:return all(x==V-{u}for u,x in H.items())
    if len(H)!=6:return False
    R=next(iter(H.values()));L=V-R
    return len(R)==len(L)==3 and all(H[u]==R for u in L) and all(H[u]==L for u in R)

def transition(G,F,Q,J):
    S=set(Q)
    assert len(S)==len(Q)==9 and len(J)in (1,2)
    missing=clique(S)-F;actual=set();used=[set(),set()];cl=[]
    for p,h in J:
        assert h in (0,1) and len(p)>=3 and len(set(p))==len(p)
        v=edge(p[0],p[-1]);inter=set(p[1:-1]);assert v in missing-actual
        actual.add(v)
        assert not inter&S and not inter&used[h];used[h]|=inter
        for a,b in zip(p,p[1:]):
            e=edge(a,b);assert e in F
            cl.append(G[e]*(-1 if h else 1))
    assert actual==missing
    return tuple(sorted(set(cl)))

def clauses(G,tag):
    F=set(G)
    k=tag[0]
    if k=='k5':
        Q=tag[1];assert len(set(Q))==5;U=clique(Q);assert U<=F
    elif k=='k33':
        A,B=map(set,tag[1:])
        assert len(A)==len(B)==3 and not A&B
        U={edge(x,y)for x,y in I.product(A,B)};assert U<=F
    elif k=='kur':
        U={tuple(e) for e in tag[1]}
        assert U<=F and is_kuratowski(U)
    else:
        assert k=='gap'
        Q,P=tag[1:]
        if len(Q)==7:
            J=Q+[P[0],P[-1]]
            return [transition(G,F,J,[(P,h)])for h in (0,1)]
        assert len(Q)==9
        # Owner flip is a second valid instance of the same graph-theoretic cut.
        return [transition(G,F,Q,P),transition(G,F,Q,[(a,1-h)for a,h in P])]
    z=[G[e]for e in U]
    return [tuple(sorted(z)),tuple(sorted(-a for a in z))]
