"""Two positive ORs using an actually shared false flag."""
from itertools import combinations,product
from pathlib import Path
import json
from exact import can_colour
from rotation_replay import verify_pages,edge
K=lambda U:set(combinations(sorted(U),2))
D=json.loads(Path(__file__).with_name('demands.json').read_text())
for d in D:
    p=d['source_or'];q=d['source_inequality'];F=set.union(*verify_pages(d))
    R=set.union(*verify_pages(p));G=set.union(*verify_pages(q))
    L={(0,5),(1,6),(2,7)}
    assert (p['n'],len(R))==(10,42) and R==K(range(10))-L
    a,b=q['ports'];B=set(q['body'])
    assert len(B)==11 and B|{a,b}==set(range(13))
    body={e for e in G if set(e)<=B}
    M={u:i for i,u in enumerate(sorted(B))}
    V={edge(M[u],M[v])for u,v in body}
    assert not can_colour(11,V,[],[],8)
    assert all(any(edge(w,t)in G for t in (a,b))for w in B)
    assert (q['n'],len(G))==(13,61)
    X,Y=[{int(a):b for a,b in Q.items()}for Q in d['omaps']]
    Z={int(a):b for a,b in d['ineq_map'].items()}
    assert set(X)==set(Y)==set(range(10)) and len(set(X.values()))==len(set(Y.values()))==10
    assert set(Z)==set(range(13)) and len(set(Z.values()))==13
    f=tuple(d['shared_false']);assert edge(X[2],X[7])==edge(Y[2],Y[7])==edge(Z[a],Z[b])==f
    assert F=={edge(T[u],T[v])for T in (X,Y)for u,v in R}|{edge(Z[u],Z[v])for u,v in G}
    L1={edge(X[u],X[v])for u,v in L-{(2,7)}};L2={edge(Y[u],Y[v])for u,v in L-{(2,7)}}
    flags=list(map(tuple,d['flags']))
    assert not L1&L2 and set(flags)==L1|L2
    expected={p for p in product((0,1),repeat=4)if all(any(p[flags.index(x)]for x in L)for L in (L1,L2))}
    assert len(expected)==9 and {tuple(k)for k,w in d['modes']}==expected
    for c,w in d['modes']:
        assert len(w)==d['n'] and all(0<=x<9 for x in w) and all(w[u]!=w[v]for u,v in F)
        assert tuple(int(w[u]==w[v])for u,v in flags)==tuple(c)
    # The two matched f endpoints cannot agree since that would forbid
    # a colour across the actual rank-nine body. Each old K10 minus the
    # matching requires a surviving match among its other two pairs.
    print('native shared false reference',d['n'],len(F),'and all nine permitted ordinary-nine modes')
