"""Independent positive replay for the split-hinge CONTROL (standard library)."""
import json
from itertools import product
from pathlib import Path
from replay import faces

def read(name):
    return json.loads(Path(__file__).with_name(name).read_text())

def extensions(E,w,n):
    lists=[set(range(9)) for _ in range(n-31)]
    for a,b in E:
        if a<31<=b: lists[b-31].discard(w[a])
    comps=[(a-31,b-31) for a,b in E if a>=31]
    return sum(all(z[a]!=z[b] for a,b in comps)for z in product(*lists))

def main():
    d=read('split-hinge.json'); a=read('mode-cover.json')
    assert d['status']=='CONTROL' and d['n']==39 and d['board_n']==31
    E=set(map(tuple,d['edges'])); A=set(map(tuple,a['edges']))
    assert len(E)==len(d['edges'])==216 and all(0<=u<v<39 for u,v in E)
    assert {e for e in E if e[1]<31}=={e for e in A if e[1]<31}
    # No edge not incident to the old hinge was discarded.
    assert {e for e in A if 31 not in e}<=E
    P=list(map(lambda page:set(map(tuple,page)),d['pages']))
    assert len(P)==len(d['rot'])==2 and not P[0]&P[1] and P[0]|P[1]==E
    assert list(map(len,P))==[110,106] and min(sum(v in e for e in E)for v in range(31,39))>=9
    for p,r in zip(P,d['rot']): faces(39,p,r)
    assert (31,38) in P[d['seam'][2]]
    w=d['word9'];assert len(w)==39 and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in E)
    N=[set() for _ in range(39)]
    for u,v in E:N[u].add(v);N[v].add(u)
    def clique(S,k):
        while len(S)>=k:
            u=min(S); S.remove(u)
            if k==1 or clique(S&N[u],k-1):return True
        return False
    assert not clique(set(range(39)),8)
    W=d['comparison_words']
    assert len(W)==14 and W[-2:]==a['blocked_words']
    assert all(len(z)==31 and set(z)==set(range(9)) and all(z[u]!=z[v]for u,v in E if v<31)for z in W)
    counts=[extensions(E,z,39) for z in W]
    assert [i for i,c in enumerate(counts)if not c]==d['blocked_indices']==[0,13]
    print('39/216',list(map(len,P)),'K8-free, proper nine-word; mode extension counts',counts)

if __name__=='__main__': main()
