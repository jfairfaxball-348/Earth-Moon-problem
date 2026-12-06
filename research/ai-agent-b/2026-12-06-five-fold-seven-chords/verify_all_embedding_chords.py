"""Independent stdlib proof from literal nonplanar subdivisions and a colouring."""
import argparse,gzip,itertools as it,json
from collections import defaultdict
from pathlib import Path

def kuratowski(E):
    Q=defaultdict(set)
    for u,v in E:
       assert u!=v and v not in Q[u]
       Q[u].add(v);Q[v].add(u)
    while True:
        p=next((v for v,s in Q.items() if len(s)==2),None)
        if p is None:break
        x,y=sorted(Q.pop(p))
        Q[x].remove(p);Q[y].remove(p)
        assert y not in Q[x],(x,y,p)
        Q[x].add(y);Q[y].add(x)
    A=set(Q)
    if len(A)==5 and all(Q[u]==A-{u} for u in A):return 'K5'
    assert len(A)==6
    B=Q[min(A)];C=A-B
    assert len(B)==len(C)==3 and all(Q[u]==C for u in B) and all(Q[u]==B for u in C)
    return 'K3,3'

def doc(q):
    n=q['n'];U=set(it.combinations(range(n),2));P=[set(map(tuple,L)) for L in q['base']];E=P[0]|P[1]
    W=set(map(tuple,q['supergraph']));assert P[0]<=U and P[1]<=U and not P[0]&P[1] and W<=U-E
    D={}
    for r in q['forbidden']:
       e=tuple(r['edge']);assert e in U-E-W and e not in D and len(r['forbidden'])==2
       for j,Y in enumerate(r['forbidden']):
          F=set(map(tuple,Y));assert len(F)==len(Y) and F<=P[j]|{e} and e in F
          kuratowski(F)
       D[e]=True
    assert set(D)==U-E-W
    c=q['colouring'];k=q['colours'];assert q['colour_state']=='SAT'
    assert len(c)==n and all(type(x)==int and 0<=x<k for x in c) and all(c[u]!=c[v] for u,v in E|W)
    print(n,len(E),len(W),len(D),2*len(D),k)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);a=p.parse_args()
    f=a.source
    if f.suffix=='.gz':
       with gzip.open(f,'rt') as x:q=json.load(x)
    else:q=json.loads(f.read_text())
    doc(q)
