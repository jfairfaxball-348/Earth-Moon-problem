"""Validate palettes and explicitly generate the terminal-pair automorphisms."""
import argparse,itertools,json
from pathlib import Path

def main():
    p=argparse.ArgumentParser();p.add_argument('evidence');a=p.parse_args()
    d=json.loads(Path(a.evidence).read_text());r=d['root'];E={tuple(q) for q in r['edges']}
    assert r['n']==19 and r['ports']==[7,8] and len(E)==95
    P=d['singletons']+[z['palette'] for z in d['equalizations']]
    assert len(d['singletons'])==19 and all(c.count(c[u])==1 for u,c in enumerate(d['singletons']))
    print(19,9,len(P))
    for c in P:
        assert len(c)==19 and set(c)==set(range(9)) and c[7]!=c[8] and all(c[u]!=c[v] for u,v in E)
        print(*(sum(1<<i for i,v in enumerate(c) if v==t) for t in range(9)))
    def swap(a,u,v):a[u],a[v]=a[v],a[u]
    G=[]
    for a,b,c,d,p,q,r,s in itertools.product(range(5),range(5),(-1,1),(-1,1),(0,1),(0,1),(0,1),(0,1)):
        t=list(range(19))
        for i in range(5):t[i]=(a+c*i)%5;t[11+i]=11+(b+d*i)%5
        if p:swap(t,7,8)
        if q:swap(t,9,10)
        if r:swap(t,17,18)
        if s:
            f=list(range(19))
            for u,v in [*((i,i+11) for i in range(5)),(6,16),(9,17),(10,18)]:swap(f,u,v)
            t=[f[j] for j in t]
        assert set(t)==set(range(19)) and {t[7],t[8]}=={7,8}
        assert {tuple(sorted((t[u],t[v]))) for u,v in E}==E
        G.append(tuple(t))
    assert len(set(G))==1600
    print(len(G))
    for t in G:print(*t)
if __name__=='__main__':main()
