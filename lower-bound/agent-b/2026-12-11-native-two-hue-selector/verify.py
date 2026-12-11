#!/usr/bin/env python3
"""Replay the two-hue selector and independently screen two odd-ring assemblies."""
from pathlib import Path
import json,itertools as I
from rotation_replay import verify_pages

def e(a,b):return tuple(sorted((a,b)))

def main():
    d=json.loads(Path(__file__).with_name('certificate.json').read_text())
    E=verify_pages(d);N=d['n'];x=d['root'];a,b=d['old_edge'];U=set(d['body'])
    assert N==13 and len(E)==62 and (a,b)in E and {e(u,x)for u in U if u not in (a,b)}<=E
    assert e(a,x) not in E and e(b,x) not in E
    K={v for v in U if sum(e(u,v)in E for u in U-{v})==10}
    J=U-K
    assert len(K)==6 and len(J)==5 and all(e(u,v)in E for u in K for v in U-{u})
    assert all(sum(e(u,v)in E for u in J-{v})==2 for v in J)
    assert set(d['words'])=={str(a),str(b)}
    for k,p in d['words'].items():
        assert len(p)==13 and set(p)==set(range(9)) and all(p[u]!=p[v]for u,v in E)
        assert p[x]==p[int(k)]
    print('13/62 native list selector, both colours realized')
    assert sum(11 not in f for f in E)==59
    for shared in (False,True):
        common={a:0,b:1}
        if shared:common[0]=2
        t=len(common);maps=[];H=set();roots=[];col=[0,1]+([2]if shared else [])
        for i in range(3):
            f=common.copy()
            for y in range(13):
                if y not in f:f[y]=t;t+=1;col.append(-1)
            maps.append(f);roots.append(f[x])
            H|={e(f[u],f[v])for u,v in E}
            p=d['words'][str(b if i%2 else a)]
            rename={p[a]:0,p[b]:1}
            if shared:rename[p[0]]=2
            rename.update(zip(sorted(set(p)-set(rename)),range(len(rename),9)))
            for z,j in f.items():col[j]=rename[p[z]]
        H|=set(I.combinations(sorted(roots),2))
        col[roots[2]]=9
        assert len(col)==t and set(col)==set(range(10)) and all(col[u]!=col[v]for u,v in H)
        # In an attempted nine-colouring all three roots must be in the same
        # two anchor colours, but they form a literal triangle.
        if shared:
            gone={f[11]for f in maps}
            F={e for e in H if set(e).isdisjoint(gone)}
            assert (t,len(H),t-len(gone),len(F))==(33,183,30,174)
            assert len(F)>6*(t-len(gone))-12
            print('shared 33/183 triangle is exact ten but fails hereditary Euler')
        else:
            p=12;Y={0,2,3,4,5,6,7,9};Z={13,14,15,16,17,18,20,23}
            assert Y.isdisjoint(Z) and p not in Y|Z and len(Y)==len(Z)==8
            assert all(e(u,v)in H for W in (Y,Z)for u,v in I.combinations(W,2))
            assert {u for u in Y if e(u,p)not in H}=={0}
            assert all(e(v,p)in H or e(v,0)in H for v in Z)
            print('disjoint 35/187 triangle is exact ten but fails the literal K9 linking test')
if __name__=='__main__':main()
