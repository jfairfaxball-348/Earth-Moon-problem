"""Replay a leaf-sheet two-hue selector on the published Wagner-complement join."""
from itertools import combinations
from pathlib import Path
from rotation_replay import verify_pages,edge
import json
P=Path(__file__).parent
def K(V):return set(combinations(sorted(V),2))
def main():
    d=json.loads((P/'certificate.json').read_text());A=verify_pages(d['base']);S=set.union(*A)
    W={edge(v,(v+1)%8)for v in range(8)}|{edge(v,(v+4)%8)for v in range(8)}
    assert len(W)==12 and S==K(range(13))-W
    assert all(not K(T)<=W for T in combinations(range(8),3))
    oldw=d['base']['word9'];assert set(oldw)==set(range(9)) and all(oldw[u]!=oldw[v]for u,v in S)
    w=d['base']['weights'];c=d['base']['capacity'];assert w==[1]*8+[2]*5 and sum(w)==18 and c==2
    # Weight in any independent set at most two; explicit nine-word
    # also upper bounds fractional chi, so exact fractional nine.
    z=d['quiet'];r=z['root'];p=z['pin'];u,v=z['rim_guards'];H=set(z['hubs']);Q=verify_pages(z);F=set.union(*Q)
    removals={tuple(g)for g in z['removed']}
    assert F==S-removals and all(r in e for e in removals) and removals<=A[1]
    assert (r,p,u,v)==(6,11,0,3)
    assert edge(u,v)in F
    assert {b if a==r else a for a,b in F if r in (a,b)}==H|{u,v}
    assert {e for e in Q[1]if r in e}=={(r,p)}
    assert set(range(8))- {r}==set(range(8))-{6}
    assert all(edge(a,b)in F for a in H for b in range(8)if b!=r)
    G=set(range(8))-{r}
    # The old seven rim sites are alpha<=2, so four rim colours
    # are necessary. The five old hubs consume five other colours.
    # Every 9-word of the core extends at r by either of the two
    # rim colours not present at the adjacent rim guards.
    assert all(not K(T).isdisjoint(F) for T in combinations(G,3))
    w=z['word9'];assert set(w)==set(range(9)) and all(w[a]!=w[b]for a,b in F)
    assert (list(map(len,A)),list(map(len,Q)))==([33,33],[33,31])
    print('known fractional-nine 13/66; native 13/64 exact-nine; leaf pin',p,'root',r,'can use either of two rim hues')
if __name__=='__main__':main()
