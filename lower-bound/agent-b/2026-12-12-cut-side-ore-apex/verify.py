from itertools import combinations,product
from pathlib import Path
import json
from rotation_replay import edge,verify_pages

D=Path(__file__).parent
d=json.loads((D/'certificate.json').read_text())
T=json.loads((D/'native-cut-cap.json').read_text());P=verify_pages(T)
K=lambda X:set(combinations(sorted(X),2))
J=lambda X,Y:{edge(a,b)for a,b in product(X,Y)}
C=lambda W:{edge(a,b)for a,b in zip(W,W[1:]+W[:1])}
F=(K(range(7))-{(0,1)})|J(range(7),range(7,12))|C(list(range(7,12)))
assert T['n']==12 and tuple(T['cut'])==(0,7) and P[0]|P[1]==F-{(0,7)}
def has9(U,F):
    A={u:{x for x in U-{u}if edge(u,x)in F}for u in U}
    def extend(L,j):
        if j==9:return True
        for i,u in enumerate(L):
            if len(L)-i<9-j:break
            if extend([v for v in L[i+1:]if v in A[u]],j+1):return True
        return False
    return extend(sorted(U),0)
for t in d['targets']:
    a,b=[d['sources'][str(n)]for n in t['sources']]
    A,B=verify_pages(a),verify_pages(b)
    e=tuple(t['cut']);x,y=e
    assert e==(34,43) and e in A[0]|A[1]
    W=d['cut_word8'];assert len(W)==a['n'] and set(W)<=set('01234567') and W[x]==W[y]
    assert all(W[p]!=W[q]for p,q in (A[0]|A[1])-{e})
    h=t['split'];M={int(k):v for k,v in t['mapping'].items()}
    assert set(M)==set(range(b['n']))-{h} and set(M.values())==set(range(a['n'],a['n']+b['n']-1))
    S=t['nonstrict_native'];Q=verify_pages(S)
    for j in (0,1):
        f=lambda u: (x,y)[j] if u==h else M[u]
        assert Q[j]==(A[j]-{e})|{edge(f(p),f(q))for p,q in B[j]}
    F0=Q[0]|Q[1];z=t['apex'];n=t['n'];F=set(map(tuple,t['edges']))
    assert n==z+1==S['n']+1 and F==F0|J({z},range(z)) and not has9(set(range(n)),F)
    w=t['word10'];p=S['word9']
    assert len(w)==n and set(w)==set(range(10)) and all(w[a]!=w[b]for a,b in F)
    assert len(p)==z and set(p)==set(range(9)) and all(p[a]!=p[b]for a,b in F0)
    print(n,len(F),'exact-ten target; apex deletion native; no K9')
