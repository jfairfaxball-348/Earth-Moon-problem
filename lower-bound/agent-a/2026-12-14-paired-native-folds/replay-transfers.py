"""Replay both transfers, real comparisons and strict board-word counts."""
import importlib.util
from itertools import product
from pathlib import Path
import json
here=Path(__file__).parent
spec=importlib.util.spec_from_file_location('replay_growth',here/'replay-native-fold-growth.py')
r=importlib.util.module_from_spec(spec)
spec.loader.exec_module(r)
def read(f):return json.loads((here/f).read_text())
def check(d):
    E=set(map(tuple,d['edges']));P=[set(map(tuple,p))for p in d['pages']]
    n=d['n'];w=d['word9']
    assert d['status']=='CONTROL' and len(E)==len(d['edges'])
    assert len(P)==len(d['rot'])==2 and P[0]|P[1]==E and not P[0]&P[1]
    assert len(w)==n and set(w)==set(range(9)) and all(0<=a<b<n and w[a]!=w[b]for a,b in E)
    for p,R in zip(P,d['rot']):r.faces(n,p,R)
    N=[set()for _ in range(n)]
    for a,b in E:N[a].add(b);N[b].add(a)
    def clique(S,k):
        while len(S)>=k:
            v=min(S);S.remove(v)
            if k==1 or clique(S&N[v],k-1):return True
        return False
    assert not clique(set(range(n)),8)
    return E,P
def count(E,w,n):
    w=list(map(int,w))
    assert len(w)==31 and set(w)==set(range(9)) and all(w[a]!=w[b]for a,b in E if b<31)
    N=[set(range(9))-{w[u]for u in range(31)if(u,v)in E}for v in range(31,n)]
    C=[(a-31,b-31)for a,b in E if a>=31]
    return sum(all(z[a]!=z[b]for a,b in C)for z in product(*N))
def main():
    A=read('packed-188.json');T=read('native-190.json')
    base,P=check(A);E,Q=check(T)
    assert len(E)==190 and list(map(len,Q))==[95,95]
    moves={(0,2),(26,30)};new={(4,31),(24,33)}
    assert Q[0]==(P[0]-moves)|new and Q[1]==P[1]|moves and E==base|new
    R=[[row[:]for row in p]for p in A['rot']]
    assert T['steps']==[[1,1,0,2,3,8],[1,1,26,30,23,29],[0,0,4,31,0,2],[0,0,24,33,26,30]]
    for h,move,a,b,x,y in T['steps']:
        if move:R[1-h][a].remove(b);R[1-h][b].remove(a)
        R[h][a].insert(R[h][a].index(x),b);R[h][b].insert(R[h][b].index(y),a)
    assert T['rot']==R
    C=list(map(tuple,T['comparisons']))
    assert C==[(17,33),(18,34),(32,34),(4,31),(24,33)]
    def row(w):return [count(E,w,35)]+[count(E-{c},w,35)for c in C]
    assert list(map(row,T['mode_words']))==T['extension_counts']==[[0,2,0,0,0,0],[0,0,3,0,0,0],[0,0,0,1,0,0],[0,0,0,0,1,0],[0,0,0,0,0,2],[0,0,0,0,1,1]]
    assert row('0125623485617345068344835726050')==[0,1,0,1,0,0]
    assert row('0128823475646371850308635521007')==[0,0,1,1,0,0]
    T=read('native-215.json');E,P=check(T)
    assert list(map(len,P))==[107,108] and (35,36) in P[0]
    assert count(E-{(35,36)},T['blocked_word'],38)==56 and not count(E,T['blocked_word'],38)
    print('35/190: five independently necessary edges plus one joint mode. 38/215: 56 to zero. Both have checked splits and nine-words.')
if __name__=='__main__':main()
