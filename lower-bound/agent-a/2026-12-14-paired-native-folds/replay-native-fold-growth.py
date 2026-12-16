"""Independently replay the new real-contact cut (standard library)."""
from itertools import product
import json
from pathlib import Path
def faces(n,P,R):
    assert len(R)==n and all(len(row)==len(set(row)) for row in R)
    D={(u,v) for u,row in enumerate(R) for v in row}
    assert D=={(u,v) for a,b in P for u,v in ((a,b),(b,a))}
    todo=set(range(n))
    while todo:
        q=[min(todo)];todo.remove(q[0])
        for u in q:
            for v in R[u]:
                if v in todo:todo.remove(v);q.append(v)
        if len(q)==1:continue
        F={(u,v) for u in q for v in R[u]};m=len(F)//2;k=0
        while F:
            x,y=start=min(F);k+=1
            while (x,y) in F:
                F.remove((x,y));x,y=y,R[y][(R[y].index(x)-1)%len(R[y])]
            assert (x,y)==start
        assert len(q)-m+k==2

def check(d):
    n=d['n'];E=set(map(tuple,d['edges']))
    P=[set(map(tuple,p))for p in d['pages']]
    assert d['status']=='CONTROL' and n==35 and len(E)==len(d['edges'])
    assert len(P)==len(d['rot'])==2 and not P[0]&P[1] and P[0]|P[1]==E
    assert all(0<=a<b<n for a,b in E)
    for p,r in zip(P,d['rot']):faces(n,p,r)
    w=d['word9'];assert len(w)==n and set(w)==set(range(9)) and all(w[a]!=w[b] for a,b in E)
    return E

def count(E,w):
    assert len(w)==31 and set(w)==set(range(9)) and all(w[a]!=w[b]for a,b in E if b<31)
    L=[set(range(9))-{w[a]for a in range(31)if (a,b)in E}for b in range(31,35)]
    C=[(a-31,b-31)for a,b in E if a>=31]
    return sum(all(z[a]!=z[b]for a,b in C)for z in product(*L))

def main():
    d=json.loads(Path(__file__).with_name('native-35-185.json').read_text())
    D=check(d['base']);E=check(d)
    assert len(D)==184 and len(E)==185 and E-D=={(1,32)} and D<E
    assert list(map(len,d['pages']))==[94,91]
    for i,p in enumerate(d['base']['pages']):assert set(map(tuple,p))<=set(map(tuple,d['pages'][i]))
    N=[set()for _ in range(35)]
    for a,b in E:N[a].add(b);N[b].add(a)
    def clique(S,k):
        while len(S)>=k:
            a=min(S);S.remove(a)
            if k==1 or clique(S&N[a],k-1):return True
        return False
    assert not clique(set(range(35)),8)
    (w,)=d['cut_words']
    assert count(D,w)==17 and count(E,w)==0
    print('35/185, 94+91 planar edges; 17 extensions of one board word are eliminated; proper nine-word')
if __name__=='__main__':main()
