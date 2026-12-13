"""Independent geometry, literal rank arguments and pre/post colouring witnesses."""
from pathlib import Path
from itertools import combinations,product
import json
from rotation_replay import verify_pages,edge
D=json.loads(Path(__file__).with_name('graphs.json').read_text())
K=lambda V:set(combinations(sorted(V),2))
U=set(range(10))
H=K(range(5))|{(u,v)for u,v in product(range(5),range(5,10))}|{edge(v,5+(v-4)%5)for v in range(5,10)}
a,b,p=10,11,12
ab=(a,b);ap=(a,p);bp=(b,p)
def proper(F,w,n):
    assert len(w)==n and all(0<=c<9 for c in w) and all(w[u]!=w[v]for u,v in F)
def shape(d,strict):
    P=verify_pages(d);F=P[0]|P[1]
    assert H=={e for e in F if set(e)<=U} and ab in F and ap in F and bp not in F
    assert {u for u in U if (u,b)not in F}=={u for u in U if (u,p)in F}
    missing=U-{u for u in U if (u,a)in F}
    assert len(missing)==int(not strict)
    return P,F,missing
P,F,X=shape(D['sender'],False);x,=X
assert ab in P[0] and edge(b,x)in P[1] and all(a not in e for e in P[1])
# H requires eight colours (five clique hues plus three for the odd cycle).
# Sender p=b would leave H without b's hue. H must use every other hue;
# it can use a's only at x, hence x=a.
for d in D['charts']:
    Q,G,_=shape(D['receivers'][d['rank']],True)
    assert ab in Q[0] and ap in Q[1] and all(p not in e for e in Q[0])
    M={int(u):v for u,v in d['mapping'].items()};assert M==({a:b,b:a,p:x}|{v:13+v for v in U})
    R=verify_pages(d);W=R[0]|R[1]
    assert R==[P[h]|{edge(M[u],M[v])for u,v in Q[h]}for h in (0,1)]
    assert d['n']==23 and len(W)==121 and tuple(d['virtual'])==bp and bp not in W
    # Receiver p'=b' would forbid that hue and a' on all of its rank-eight body.
    # Since a' and b' are adjacent, only seven colours would remain. This
    # contradicts x=a in the sender whenever p=b. The virtual pair stays absent.
    proper(W,d['word9'],23);assert d['word9'][b]!=d['word9'][p]
    assert len(d['reserves'])==6 and len({tuple(e)for e,_,_ in d['reserves']})==6
    assert {h for _,h,_ in d['reserves']}=={0,1}
    for e,h,w in d['reserves']:
        e=tuple(e)
        assert e in R[h] and b in e and e[1]>=13
        proper(W-{e},w,23);assert w[b]==w[p]==w[e[1]]
    print('23/121: absent terminal pair forced unequal; six actual reserves on both layers restore equality if individually omitted')
    # Both rotations still certify planarity if the virtual pair is added
    # as an actual chord in page 0. Do not include this chord in the fold.
    ghost=dict(n=23,pages=[sorted(R[0]|{bp}),sorted(R[1])],rot=[d['ghost'],d['rot'][1]])
    assert verify_pages(ghost)==[R[0]|{bp},R[1]]

    # The fold has the same non-nine obligation (b and p would lift to equal).
    L={u:11 if u==12 else u-int(u>12)for u in range(23)}
    E={edge(L[u],L[v])for u,v in W}
    P0=d['fold'];assert E==set(map(tuple,P0['edges']))
    assert P0['n']==22 and len(E)==6*22-12
    w=P0['word10'];assert len(w)==22 and set(w)==set(range(10)) and all(w[u]!=w[v]for u,v in E)
    assert not any(K(Z)<=E for Z in combinations(range(22),9))
    T=set(P0['adhesion']);assert T=={a,b,x} and edge(a,x)not in E
    AA=set(range(10))-{x};BB={L[u]for u in range(13,23)}
    assert AA and BB and AA|BB|T==set(range(22)) and not K(T)<=E
    assert all(edge(u,v)not in E for u,v in product(AA,BB))
    print('open chord on page 0; K9-free exact-ten 22/120 fold excluded by its incomplete 3-separator')
