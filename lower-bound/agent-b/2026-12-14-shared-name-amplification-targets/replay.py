"""Exact chromatic certificates, with no asserted two-page split."""
from pathlib import Path
from itertools import combinations,product
import json

def e(a,b):return tuple(sorted((a,b)))
def K(V):return set(combinations(sorted(V),2))
def J(A,B):return {e(a,b)for a,b in product(A,B)}
def proper(n,E,w,k):
 assert len(w)==n and set(w)<=set(range(k))
 assert all(w[u]!=w[v]for u,v in E)
def check(d):
 n=d['n'];A=d['arms'];P=d['references'];G=d['guards'];Y=d['flags'];M=set(d['names']);S=set(d['share']);u=len(G)
 assert len(P)==len(Y)==len(A)==len(set(P))==len(set(Y))
 R=set.union(*map(set,A))
 assert not (set(P)&set(G)) and not R&(set(P)|set(G)) and R|set(P)|set(G)==set(range(n))
 assert all(len(X)==len(set(X))==9-u for X in A)
 assert all(set(X)&set(Z)==S for X,Z in combinations(A,2))
 assert M<=S and 0 in S
 assert all(y in X and y not in S for y,X in zip(Y,A))
 F=set.union(*(K(X)-{e(0,y)}for X,y in zip(A,Y)))|K(G)|J(G,R)|J(G,P)
 for p,X in zip(P,A):F|=J([p],set(X)-M)
 Yc=set(map(tuple,d['ycomparisons']));Pc=set(map(tuple,d['pcomparisons']))
 F|=Yc|Pc
 assert F==set(map(tuple,d['edges'])) and len(F)==len(d['edges'])
 assert all(0<=u<v<n for u,v in F)
 groups=d['groups'];labels=sorted(set(groups));s=len(M)
 assert len(groups)==len(A)
 if len(labels)==len(groups):
  assert len(A)==s+2 and K(Y)<=Yc and K(P)<=Pc
 else:
  assert len(labels)==s+1 and all(groups.count(j)>=2 for j in labels)
  assert all((e(Y[i],Y[j])in Yc if groups[i]==groups[j] else e(P[i],P[j])in Pc)
             for i,j in combinations(range(len(A)),2))
 # In a 9-word, each arm whose y is different in colour from shared
 # site 0 uses all 9-u colours outside the universal guards.
 # The corresponding p must pick its hue from the s common names.
 # A Y-clique has at most one deficient arm. In the first case this
 # gives s+1 full arms whose p sites form a clique; in the grouped
 # case, take one full arm per group and obtain the same clique.
 proper(n,F,d['word10'],10)
 for t,w in d['open_comparisons']:
  q=tuple(t);assert q in F and w[q[0]]==w[q[1]]
  proper(n,F-{q},w,9)
 print('exact ten; split unverified:',n,len(F),'open equal-end nine words:',len(d['open_comparisons']))

if __name__=='__main__':
 for d in json.loads(Path(__file__).with_name('graph.json').read_text()):check(d)
