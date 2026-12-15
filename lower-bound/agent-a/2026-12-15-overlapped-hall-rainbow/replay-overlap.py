"""Inputs: A #1415 clear.json, composite-clear.json; A #1406 replay-four-folds.py."""
import json,runpy,sys
from pathlib import Path
from itertools import combinations,product
r=Path(__file__).parent
a,b=map(lambda f:json.loads(Path(f).read_text()),sys.argv[1:3])
faces=runpy.run_path(sys.argv[3])['faces']
def edge(a,b):return tuple(sorted((a,b)))
def edges(g):return {tuple(e)for e in g['edges']}
def pages(g):return [{tuple(e)for e in p}for p in g['pages']]
P=pages(b);A=edges(b);H=a['ports'];J=b['ports2'];U=sorted(set(H)|set(J))
C=sorted(set(range(11))-set(H));M={int(i):v for i,v in b['m'].items()};D=[M[i]for i in C]
assert set(C).isdisjoint(D) and A==edges(a)|{edge(M[u],M[v])for u,v in edges(a)}
def patterns(w=()):
 if len(w)==len(U):yield w;return
 for h in range(max(w,default=-1)+2):yield from patterns(w+(h,))
def local(w,s,sites,ports):
 R=[set(range(9))-{w[u]for u in ports if edge(u,v)in A}for v in sites]
 def ok(L):
    return all(len(set().union(*Y))>=i for i in range(1,len(L)+1)for Y in combinations(L,i))
 return {h for h in R[s] if ok([L-{h}for i,L in enumerate(R)if i!=s])}
def bad(X,w):
 return len({w[u]for u in X[:5]})==5 and w[X[2]]==w[X[5]]
for pair in [(0,17),(1,13),(1,17)]:
 g=json.loads((r/f'fold-{pair[0]}-{pair[1]}.json').read_text())
 a0,b0=pair
 m=[u-int(u>b0)if u!=b0 else a0 for u in range(18)]
 assert m==g['map'] and g['fold']==list(pair)
 T=[{edge(m[u],m[v])for u,v in p}for p in P];Q=pages(g);F=edges(g)
 assert Q[0]|Q[1]==F==T[0]|T[1] and not Q[0]&Q[1] and all(q<=p for q,p in zip(Q,T))
 assert [len(q)for q in Q]==[33,35] and len(F)==68
 for q,W in zip(Q,g['rot']):faces(17,q,W)
 w=g['word9'];assert set(w)==set(range(6)) and all(w[u]!=w[v]for u,v in F)
 assert {edge(m[u],m[v])for u,v in combinations(C+[H[0]],2)}<=F
 count=[0,0,0,0];blocked=[]
 for k in patterns():
    w=dict(zip(U,k));L=local(w,C.index(a0),C,H);R=local(w,D.index(b0),D,J)
    assert (not (L and R))==(bad(H,w) or bad(J,w))
    if not (L and R):count[0]+=1
    elif not L&R:
        count[1]+=1;blocked.append([list(k),sorted(L),sorted(R)])
    else:count[2]+=1
    if b0==D[-1]:
        # Apart from already excluded patterns, rainbow on the right is exactly the joint loss.
        assert bool(L&R)==(not bad(H,w) and len({w[u]for u in J[:5]})<5)
 assert count==g['counts'] and blocked==g['blocked']
 if b0==D[-1]:
    Y=[m[u]for u in J[:5]];G=[m[u]for u in D]
    assert {edge(u,v)for u,v in product(G,Y)}|{edge(u,v)for u,v in combinations(G,2)}<F
 print(pair,count[:3])
print('Both exceptional overlaps force right nonrainbow; ordinary/ordinary control preserves all 4066 states.')
