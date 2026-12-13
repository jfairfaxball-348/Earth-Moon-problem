"""Independently replay the native constraints and two exactly-ten targets."""
from pathlib import Path
from itertools import combinations,product
import json
from rotation_replay import verify_pages,edge
from exact import can_colour
H=Path(__file__).resolve().parent
read=lambda f:json.loads((H/f).read_text())
K=lambda s:set(combinations(sorted(s),2))
def word(w,n,F,k):
    assert len(w)==n and all(0<=a<k for a in w)and all(w[u]!=w[v]for u,v in F)
def modes(d,F,L,k):
    D={tuple(u):w for u,w in d['modes']}
    assert set(D)==set(k)
    for u,w in D.items():
        word(w,d['n'],F,9)
        assert tuple(int(w[a]==w[b])for a,b in L)==u
    for u in product((0,1),repeat=len(L)):
        assert can_colour(d['n'],F,L,u)==(u in D)
def nand_structure(F,V,P,Q):
    assert not set(P)&set(Q)
    assert any(edge(x,y)in F for x,y in product(P,Q))
    assert all(any(edge(v,u)in F for u in R)for v,R in product(V,(P,Q)))
for d in read('sparse.json'):
    U=d['source'];N=U['n'];a=d['root'];body=set(range(N))-{a}
    A={tuple(e)for R in U['pages']for e in R};V={tuple(e)for e in d['body']}
    assert V=={e for e in A if a not in e} and all(edge(a,u)in A for u in body)
    compact={u:i for i,u in enumerate(sorted(body))}
    B={edge(compact[u],compact[v])for u,v in V}
    assert not can_colour(N-1,B,[],(),7)and can_colour(N-1,B,[],(),8)
    F=set.union(*verify_pages(d));P,Q=map(tuple,d['flags'])
    assert P==(a,N) and Q==(N+1,N+2) and not any(a in e for e in d['pages'][1]) and not any(N in e for e in d['pages'][0])
    assert (d['n'],len(F))in {(16,75),(17,80)} and {e for e in F if set(e)<=body}==V
    nand_structure(F,body,P,Q);modes(d,F,[P,Q],{(0,0),(0,1),(1,0)})
    print('native sparse rank-eight NAND',d['n'],len(F))
d=read('aligned.json');F=set.union(*verify_pages(d));a,b,c,e=d['terminals'];L=list(map(tuple,d['flags']))
I=[set(a)for a in d['aligned']];assert not I[0]&I[1] and len(I[0]|I[1])==10
assert all(edge(u,v)in F for S,P in zip(I,((a,c),(b,e)))for u,v in product(S,P))
assert {(a,c),(b,e)}<={tuple([u,v])for u,v in F} or {edge(a,c),edge(b,e)}<=F
M={u:i for i,u in enumerate(sorted(I[0]|I[1]))};H0={edge(M[u],M[v])for u,v in F if u in M and v in M}
assert not can_colour(10,H0,[],[],7)and can_colour(10,H0,[],[],8)
assert L==[edge(a,b),edge(c,e),edge(a,e),edge(b,c)]
modes(d,F,L,{u for u in product((0,1),repeat=4)if sum(u)<=1})
print('native aligned NAND',d['n'],len(F),'all five four-flag modes')
core=read('positive.json');Y=set.union(*verify_pages(core))
P=[(0,1),(2,3),(4,5),(6,7)]
assert Y==K(range(11))-set(P)
big=read('network.json');F=set.union(*verify_pages(big));word(big['word9'],68,F,9)
Z=[set(),set()]
assert len(big['gates'])==6 and {tuple(sorted(x[:2]))for x in big['layout']}==K(range(4))
for i,(p,d)in enumerate(zip(big['layout'],big['gates'],strict=True)):
    a,b,f=p;M={0:2*a+f,1:2*a+1-f,2:2*b+f,3:2*b+1-f}|{u:8+10*i+u-4 for u in range(4,14)}
    A=[set(map(tuple,P))for P in d['pages']];R=A[0]|A[1];B=d['body'];C=set(d['anchor']);S=d['rim']
    assert len(C)==len(set(S))==5 and C|set(S)==set(B) and not C&set(S)
    assert K(C)|{edge(x,y)for x,y in product(C,S)}|{edge(S[u],S[(u+1)%5])for u in range(5)}<=R
    nand_structure(R,B,(0,1),(2,3))
    for h in (0,1):Z[h]|={edge(M[u],M[v])for u,v in A[h^f]}
assert Z==[set(map(tuple,R))for R in big['pages']]
arc=lambda u:u if u<8 else u+60
t=read('targets.json')
for name in ('dense','two_demands'):
    r=t[name];H1=set(map(tuple,r['edges']))
    assert (r['n'],len(H1))==((71,411)if name=='dense'else(80,454))
    word(r['word10'],r['n'],H1,10)
    if name=='dense':assert H1==F|{edge(arc(u),arc(v))for u,v in Y}
    else:
       C=[set(range(4*k,4*k+4))|set(range(68+6*k,74+6*k))for k in (0,1)]
       assert H1==F|set.union(*(K(V)-set(P)for V in C))
    # At most one of the four flags by the actual network. Each positive
    # geometry demands >=2 marked equalities by the explicit omitted edges.
    print(name,r['n'],len(H1),'exact ten, no certified whole split')
