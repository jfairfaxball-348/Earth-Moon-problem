"""Literal replay of the labelled geometry and colour certificates."""
from itertools import combinations
from pathlib import Path
import json

def ed(a,b):return tuple(sorted((a,b)))
def clique(U):return {ed(a,b) for a,b in combinations(U,2)}
def join(U,V):return {ed(a,b) for a in U for b in V}
def cyc(U):return {ed(a,b) for a,b in zip(U,U[1:]+U[:1])}

def main():
    z=json.loads(Path(__file__).with_name('candidate.json').read_text())
    n=z['n'];E={tuple(e) for e in z['edges']};c=z['colouring10']
    assert n==22 and len(E)==len(z['edges'])==120
    assert all(0<=u<v<n and c[u]!=c[v] for u,v in E)
    assert len(c)==n and set(c)==set(range(10))
    old=z['old_lift']
    assert old['n']==21 and old['ports']==[0,1] and old['old_labels']==[7,8,*range(19,38)]
    f=lambda u:max(0,u-1)
    assert len(old['edges'])==98
    assert {ed(f(u),f(v)) for u,v in old['edges']}=={e for e in E if e[1]<20}
    A=tuple(range(1,6));B=tuple(range(11,16))
    P=(6,7,8,9,10,21);Q=(16,17,18,19,20)
    expected=(cyc(A)|cyc(B)|join(A,P)|join(B,Q)|clique(Q)|
              (clique(P)-{(6,7),(6,21)})|join([0],range(1,22))|
              join([6],set(B+Q)-{16})|{(7,16),(16,21)})
    assert expected==E
    S={0,6,*range(11,21)}
    assert len(S)==12 and sum(u in S and v in S for u,v in E)==60
    T={u for e in E for u,v in (e,e[::-1]) if u in S and v not in S}
    assert T=={0,6,16}
    options=[(len(W),clique(W)) for k in range(4) for W in combinations(sorted(T),k) if clique(W)<=E]
    m=max(a+b for a,X in options for b,Y in options if not X&Y)
    assert m==4 and 6*n-12-len(E)<6-m
    print('exact ten by the two cycle/bank forcing argument; all two-page placements excluded')
if __name__=='__main__':main()
