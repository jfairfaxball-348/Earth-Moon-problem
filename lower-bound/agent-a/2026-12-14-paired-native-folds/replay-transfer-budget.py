"""Checked lower bound on transfers relative to the pinned 35/188 ownership."""
from itertools import product
import json
from pathlib import Path
def read(name):
    return json.loads(Path(__file__).with_name(name).read_text())
def subdivision(E):
    N={}
    for a,b in E:
        assert 0<=a<b<35
        N.setdefault(a,set()).add(b);N.setdefault(b,set()).add(a)
    while True:
        v=next((x for x in N if len(N[x])==2),None)
        if v is None:break
        a,b=N.pop(v);N[a].remove(v);N[b].remove(v)
        if b in N[a]:return False
        N[a].add(b);N[b].add(a)
    if len(N)==5:return all(len(x)==4 for x in N.values())
    if len(N)!=6:return False
    a=min(N);X=N[a];Y=set(N)-X
    return len(X)==len(Y)==3 and all(N[x]==Y for x in X) and all(N[y]==X for y in Y)

def main():
    P=[set(map(tuple,p))for p in read('packed-188.json')['pages']]
    assert not P[0]&P[1] and len(P[0]|P[1])==188
    A=[(4,31),(24,33)]
    H=[set(map(tuple,c))for c in read('transfer-budget.json')]
    assert len(H)==10 and all(map(subdivision,H))
    count=0
    for b in product((0,1),repeat=2):
        for move in [None]+sorted(P[0]|P[1]):
            Q=[P[j]|{e for i,e in enumerate(A)if b[i]==j}for j in (0,1)]
            if move:
                j=int(move in P[1]);Q[j].remove(move);Q[1-j].add(move)
            assert any(len(q)>99 or any(c<=q for c in H) for q in Q)
            count+=1
    assert count==756
    print('756 at-most-one-transfer placements blocked by 10 verified subdivisions or Euler cap')
if __name__=='__main__':main()
