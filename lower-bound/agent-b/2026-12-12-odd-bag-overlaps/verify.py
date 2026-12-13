from itertools import combinations,product
from pathlib import Path
import json
from rotation_replay import verify_pages,edge

D=json.loads(Path(__file__).with_name('certificates.json').read_text())
def K(V):return set(combinations(sorted(V),2))
def E(F):return {edge(*f)for f in F}
def mask(n):return [edge(i,(i+2)%n)for i in range(n)]
def canon(S,L):
    n=len(S);J=mask(n);M=dict(zip(J,L))
    return min((tuple(S[(r+j*s)%n]for j in range(n)),tuple(M[edge((r+a*s)%n,(r+b*s)%n)]for a,b in J))for r,s in product(range(n),(1,-1)))
def setup(S,L):
    B=[];c=0;n=len(S)
    for d in S:B.append(list(range(c,c+d)));c+=d
    K0=set().union(*(K(s)for s in B))
    X={edge(u,v)for i in range(n)for u,v in product(B[i],B[(i+1)%n])}
    M={i:i for i in range(c)}
    A=[x.copy()for x in B]
    for (a,b),g in zip(mask(n),L):
        for _ in range(g):
            x=A[a].pop();y=A[b].pop();M[y]=x
    W=sorted(set(M.values()));M={x:W.index(v)for x,v in M.items()}
    Y={edge(M[u],M[v])for u,v in K0|X}
    assert all(a<b for a,b in Y)
    return len(W),Y,X,K0,B,M
def has(n,F,k):
    A=[{b for a,b in F if a==u}for u in range(n)]
    def test(S,k):
        if not k:return True
        while len(S)>=k:
            u=min(S);S=S-{u}
            if test(S&A[u],k-1):return True
        return False
    return test(set(range(n)),k)
def trianglefree(n,F):
    return not any(K(W)<=F for W in combinations(range(n),3))
X={(tuple(v['shape']),tuple(v['overlap'])):E(v['triangle_free'])for v in D['five_witnesses']}
shapes=sorted({canon(S,(0,)*5)[0]for S in product(range(1,8),repeat=5)
              if 19<=sum(S)<=20 and all(S[i]+S[(i+1)%5]<=8 for i in range(5))})
seen=set();count=0
for S in shapes:
    J=mask(5)
    for L in product(*(range(min(S[a],S[b])+1)for a,b in J)):
        if any(L[i]+L[(i-2)%5]>S[i]for i in range(5))or (S,L)!=canon(S,L):continue
        n,Y,_,_,_,_=setup(S,L)
        tag=n,frozenset(Y)
        if tag in seen:continue
        seen.add(tag);count+=1
        if len(Y)>6*n-12 or has(n,Y,9):continue
        W=X[S,L]
        assert W<=Y and len(W)>4*n-8 and trianglefree(n,W)
print('Five-bag exact quotient screen:',count,'distinct labelled cases checked.')
s=(4,)*7;count=0
for L in product(range(5),repeat=7):
    if any(L[i]+L[(i-2)%7]>4 for i in range(7))or (s,L)!=canon(s,L):continue
    n,Y,X,K0,B,M=setup(s,L)
    count+=1
    if len(Y)>6*n-12:continue
    F={edge(M[u],M[v])for u,v in X}
    assert F<=Y and len(F)>4*n-8 and trianglefree(n,F)
assert count==546
print('Seven-bag exact quotient screen: original and 545 nontrivial canonical cases.')
g=D['native'];P=verify_pages(g);A=P[0]|P[1];n=g['n']
assert n==20 and len(A)==98 and list(map(len,P))==[51,47]
assert set().union(*(K(b)for b in g['bags']))<=A
w=g['word8'];assert len(w)==n and set(w)==set(range(8))and all(w[a]!=w[b]for a,b in A)
assert has(n,A,8) and has(n,K(range(n))-A,3) and not has(n,K(range(n))-A,4)
print('20/98 native clipped layout, exact eight and independence number three.')
