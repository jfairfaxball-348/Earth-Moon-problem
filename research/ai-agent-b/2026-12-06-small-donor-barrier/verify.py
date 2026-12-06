#!/usr/bin/env python3
"""Replay the arithmetic lower bound and four donor obstructions."""
import argparse,hashlib,itertools as it
from functools import lru_cache
from pathlib import Path
import networkx as nx
INF=10**9
@lru_cache(None)
def lower(k,n):
 if n<k:return INF
 if k<=2:return k-1 if n==k else INF
 if k==3:return n if n%2 else INF
 if n==k:return k*(k-1)//2
 if n==k+1:return INF
 d=2*(k-1)
 ky=((k+1)*(k-2)*n-k*(k-3)+d-1)//d
 if n>=2*k-1:return ky
 return max(ky,min(lower(a,b)+lower(k-a,n-b)+b*(n-b)
                   for a in range(1,k) for b in range(1,n)))

def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--catalogue',type=Path,help='complete Lalonde crit_13_7.g6 from the cited source')
 a=p.parse_args()
 assert [lower(8,n) for n in range(8,15)]==[28,INF,40,45,49,52,54]
 fact=set()
 for k in range(1,8):
    for n in range(1,14):
       if lower(k,n)+lower(8-k,14-n)+n*(14-n)<=55:
          fact.add(tuple(sorted(((k,n),(8-k,14-n)))))
 assert fact=={((1,1),(7,13))}
 source=Path(__file__).with_name('low-density.g6').read_bytes().splitlines()
 if a.catalogue is not None:
    data=a.catalogue.read_bytes()
    assert hashlib.sha256(data).hexdigest()==Path(__file__).with_name('catalogue.sha256').read_text().strip()
    lines=data.splitlines()
    assert len(lines)==25_355 and all(len(s)==14 and s[0]==76 for s in lines)
    assert [s for s in lines if sum((c-63).bit_count() for c in s[1:])<=42]==source
 assert len(source)==4
 for code in source:
    G=nx.from_graph6_bytes(code)
    assert len(G)==13 and G.number_of_edges()<=42
    C=[set(S) for S in nx.find_cliques(G) if len(S)>=6]
    assert any(not (A&B) for A,B in it.combinations(C,2))
    print(code.decode(),G.number_of_edges(),'two disjoint K6s')
 print('small-donor obstruction checked')
if __name__=='__main__':main()
