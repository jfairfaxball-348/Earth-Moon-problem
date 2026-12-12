"""Check exact Ore return supports and retained real reserve colour words."""
import json
from pathlib import Path
from itertools import combinations,product
from rotation_replay import verify_pages,edge
K=lambda U:set(combinations(sorted(U),2))
D=json.loads(Path(__file__).with_name('graphs.json').read_text())
def partitions(V,F,s):
    if not V:
        if s==0:yield ()
        return
    x,*Y=V
    if s:
        for L in partitions(Y,F,s-1):yield ((x,),)+L
    for y in Y:
        if edge(x,y)not in F:
            for L in partitions([z for z in Y if z!=y],F,s):yield ((x,y),)+L
def word(n,E,w):
    assert len(w)==n and all(0<=c<9 for c in w) and all(w[u]!=w[v]for u,v in E)
for z in D:
    n=z['n'];P=verify_pages(z);G=P[0]|P[1];F={e for e in G if max(e)<15}
    A={13,14};V=set(range(13));U=set(range(7,13));H=(K(range(7))-{(0,1)})|K(U)|{(0,u)for u in (7,8)}|{(1,u)for u in (9,10,11,12)}
    B=H|K(A)|{edge(a,u)for a,u in product(A,V)}
    assert B<=F and set.union(*verify_pages(z['seed']))==B and z['seed']['k']==7
    # The split Ore pair requires seven body hues, plus the two apex names.
    assert all(any(e in B for e in combinations(q,2))for q in combinations(range(15),3))
    r=tuple(z['reserve']);assert r in G and r not in B
    word(n,G-{r},z['pre']);assert z['pre'][r[0]]==z['pre'][r[1]]
    word(n,G,z['word9'])
    W=set(z['observer']);X={e for e in G if max(e)==15}
    assert n in (15,16) and X=={(u,15)for u in W}
    if W:assert len(W)==9 and set(r)<=W
    L=[set(U)-{v for v in U if edge(u,v)in F}for u in (0,1)]
    count=same=0;shapes=set()
    for P0 in partitions(range(15),F,3):
      if W and not any(set(C).isdisjoint(W)for C in P0):continue
      c=[{v for v in U if edge(u,v)in P0}for u in (0,1)]
      assert all(C<=T and len(C)<=1 for C,T in zip(c,L,strict=True))
      eq=(0,1)in P0
      assert (not any(c) if eq else any(c))
      shapes.add((eq,*[tuple(sorted(D))for D in c]))
      count+=1;same+=eq
    assert [count,same]==z['exact']
    print(n,len(G),'reserve',r,'return sites',*[sorted(Q)for Q in L],'exact old words',count,'root-equal',same,'boundary patterns',len(shapes))
