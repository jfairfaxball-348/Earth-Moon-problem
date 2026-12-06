"""Check exact one-carrier-per-page exposure, including the two exceptions."""
import collections,gzip,itertools as it,json
from pathlib import Path
import networkx as nx
from verify import graph

def possible(E,S):
 return nx.check_planarity(graph(9,E|{(u,8) for u in S}))[0]

def maximal(E,V):
 W=[]
 for t in range(8,0,-1):
    if len(E)+t>21:continue
    for C in it.combinations(sorted(V),t):
       T=set(C)
       if any(T<=Q for Q in W):continue
       if possible(E,T):W.append(T)
 return W

def main():
 D=Path(__file__).resolve().parent
 H=json.loads(gzip.decompress((D/'cores.json.gz').read_bytes()))
 X=json.loads(gzip.decompress((D/'exposures.json.gz').read_bytes()))
 U=tuple(it.combinations(range(8),2));T=set(U);R=H['red_masks'];V=set(range(8))
 assert len(X)==len(R)==2198;seen=set();tot=collections.Counter()
 for q in X:
    i=q['index'];assert 0<=i<len(R) and i not in seen;seen.add(i)
    a,b=map(set,q['supported']);assert a<=V and b<=V
    k=q['maximum'];assert len(a|b)==k and k in (6,7)
    E={e for j,e in enumerate(U) if R[i]>>j&1}
    assert possible(E,a) and possible(T-E,b)
    # The universal upper bound seven is the K9 obstruction. For
    # the exceptional cases explicitly check the stronger bound.
    if k==6:
       A=maximal(E,V);B=maximal(T-E,V)
       assert max(len(a0|b0) for a0,b0 in it.product(A,B))==6
       assert H['complements'][i]==i
    tot[k]+=1
 assert tot=={7:2196,6:2}
 print('Verified one-plus-one maximum: 7 for 2,196 classes, 6 for two self-complementary classes.')
if __name__=='__main__':main()
