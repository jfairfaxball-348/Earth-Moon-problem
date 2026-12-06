"""Verify the labelled exchange cover and its literal rejection certificates."""
import collections,gzip,itertools as it,json
from pathlib import Path
D=Path(__file__).resolve().parent

def edge(u,v):return min(u,v),max(u,v)
def main():
 A=json.loads(gzip.decompress((D/'evidence.json.gz').read_bytes()))
 H=json.loads((D.parent/'2026-12-05-open-trim-exchange-frontier'/'two-edge-trim.json').read_text())
 n=H['n'];E=set(map(tuple,H['edges']));G=A['generators']
 U={24,27,28,29,30,31};S={0,1,25,26};W=set(range(n))-U-S
 bridge={edge(u,v) for u in U for v in W};diag=set(it.combinations(sorted(S),2))-E;L=bridge|diag
 assert n==32 and len(E)==177 and len(L)==134 and not L&E
 for g in G:
     assert sorted(g)==list(range(n))
     assert {edge(g[u],g[v]) for u,v in E}==E
     assert {edge(g[u],g[v]) for u,v in L}==L
 T=set(it.product(E,L));Q=collections.Counter();total=0
 for q in A['rows']:
    a,b=map(tuple,q['case']);seed=(a,b);assert seed in T
    Z={seed};R=[seed]
    for x,y in R:
       for g in G:
          p=(edge(g[x[0]],g[x[1]]),edge(g[y[0]],g[y[1]]))
          if p not in Z:Z.add(p);R.append(p)
    assert len(Z)==q['weight'] and Z<=T;T-=Z;total+=len(Z)
    k=q['proof'];Q[k]+=1
    if k=='nine-colouring':
       e,f,C=q['receipt'];e,f=tuple(e),tuple(f)
       assert (e,f) in Z and len(C)==n and all(0<=c<9 for c in C)
       assert all(C[u]!=C[v] for u,v in (E-{e})|{f})
    else:
       assert k=='literal-K9'
       X=q['vertices'];assert len(X)==len(set(X))==9 and all(0<=u<n for u in X)
       assert set(it.combinations(sorted(X),2))<=(E-{a})|{b}
 assert not T and total==23718 and Q=={'nine-colouring':188,'literal-K9':2}
 print('Verified',len(A['rows']),'orbits covering',total,'single swaps:',dict(Q))
if __name__=='__main__':main()
