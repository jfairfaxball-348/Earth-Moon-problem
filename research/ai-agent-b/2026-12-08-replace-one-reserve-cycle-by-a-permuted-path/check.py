"""Replay reserve selection on asymmetric rails and the prior sparse obstruction."""
import itertools as it,json
from pathlib import Path
P=Path(__file__).resolve().parent
def e(u,v):return min(u,v),max(u,v)
def E(L):return {e(*f)for f in L}
def K(A):return E(it.combinations(sorted(A),2))
def J(A,B):return E(it.product(A,B))
for name in ('target-38-212.json','target-52-296.json'):
    z=json.loads((P/name).read_text());n=z['n'];G=z['selectors'];m=len(G);a,b,w=z['actual_shared_body']
    assert [a,b,w]==[0,1,2] and m>=5 and m%2==1 and n==7*m+3
    assert all(U[:3]==[a,b,w] and len(U)==10 for U in G)
    assert len(set(u for U in G for u in U[3:]))==7*m
    X=[U[3]for U in G];Y=[U[4]for U in G]
    C={e(X[i],X[(i+1)%m])for i in range(m)}
    pi=z['y_order'];assert set(pi)==set(range(m)) and len(pi)==m
    D={e(Y[u],Y[v])for u,v in zip(pi,pi[1:])}
    A=set.union(*(K(U)-{e(a,U[3]),e(b,U[4])}for U in G))|C|D
    assert E(z['x_cycle'])==C and E(z['y_path'])==D and E(z['edges'])==A and len(A)==42*m+2
    for S in it.chain.from_iterable(it.combinations(range(m),j)for j in range(m+1)):
        W=set(S)
        ind=not any(i in W and (i+1)%m in W for i in range(m))
        cover=all(i in W or j in W for i,j in zip(pi,pi[1:]))
        assert not(ind and cover)
    c=z['colouring10'];assert len(c)==n and set(c)<=set(range(10)) and all(c[u]!=c[v]for u,v in A)
    print(n,len(A),'exact ten on the actual labels, native split not claimed')
for name in ('native-ring3-26-127.json','native-ring5-42-211.json'):
    z=json.loads((P.parent/'2026-12-08-bring-both-reserves-into-the-selector-frames'/name).read_text())['exact']
    F=E(z['edges']);a,b=z['reserves'];U,V=map(list,z['groups'][:2]);x=U[0];x1=V[0];V.remove(V[1])
    # b's non-neighbours are all of U, a clique. a's are the joined x pair.
    S=set(U+V+[a,b]);B=K(U)|K(V)|J([a],set(U+V)-{x,x1})|J([b],V)|{e(x,x1),e(a,b)}
    assert len(S)==17 and len(B)==71 and B<=F
    assert all(K(T)&B for T in it.combinations(S,3))
    print(z['n'],len(F),'non-biplanar by literal alpha-two 17/71 core')
