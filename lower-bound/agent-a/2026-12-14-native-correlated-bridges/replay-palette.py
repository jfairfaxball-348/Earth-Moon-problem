"""Verify every seven-clique / outside-site separation on two exact bases."""
from pathlib import Path
import json

def read(name):
    return json.loads(Path(__file__).with_name(name).read_text())

def check(d,x):
    n=d['n'];E=set(map(tuple,d['edges']));N=[set()for _ in range(n)]
    for u,v in E:N[u].add(v);N[v].add(u)
    def cliques(start,sites):
        if len(start)==7:
            yield start
            return
        for v in sorted(sites):
            sites.remove(v)
            if len(sites)>=6-len(start):
                yield from cliques(start+(v,),sites&N[v])
    C=list(cliques((),set(range(n))))
    assert C==list(map(tuple,x['cliques'])) and len(C)==20 and not x['left']
    W=x['words']
    for w in W:
        assert len(w)==n and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in E)
    for K in C:
        for v in set(range(n))-set(K):
            assert any(all(w[v]!=w[u]for u in K)for w in W)
    print(n,len(E),len(C)*(n-7),'verified outside-site separations')

if __name__=='__main__':
    D=read('native-bridges.json')
    X=read('palette-cover.json')
    assert len(D)==len(X)==2
    for d,x in zip(D,X):check(d['base'],x)
