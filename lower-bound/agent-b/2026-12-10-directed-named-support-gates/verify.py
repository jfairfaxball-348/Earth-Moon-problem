"""Standard-library verification of the colour half only."""
from itertools import combinations,product
from pathlib import Path
import json

def e(a,b):return tuple(sorted((a,b)))
def K(U):return set(combinations(sorted(U),2))
def main():
    D=json.loads(Path(__file__).with_name('target.json').read_text())
    H=(K(range(7))-{(0,1)})|(K((0,7,8,9,10,11,12))-{(0,7)})|{(1,7)}
    assert H=={tuple(f)for f in D['H']} and len(H)==41
    assert [a for a in combinations(range(13),7)if K(a)<=H]==[]
    C=[set(a)for a in combinations(range(13),6)if K(a)<=H]
    assert C and all(b&{2,8}and b-{2,8}for b in C)
    # Both K7-e subgraphs force, in six colours, their deleted endpoints
    # to agree. The remaining bridge (1,7) rules this out.
    base=K(range(10))-{(0,3),(1,2)}
    E=base.copy()
    assert D['roles']==[[[2,8],[1,2,0,4]],[[2,8],[0,3,1,4]]]
    for i,(I,(x,y,u,t))in enumerate(D['roles']):
        M={a:10+13*i+a for a in range(13)}
        assert {int(a):b for a,b in D['maps'][i].items()}==M
        hh={e(M[a],M[b])for a,b in H}
        assert hh=={tuple(f)for f in D['body'][i]}
        assert (e(x,y)not in base and K([x,u,t])<=base and K([y,u,t])<=base)
        E|=hh|{e(M[a],b)for a in range(13)for b in (u,t,x if a in I else y)}
    assert E=={tuple(f)for f in D['edges']} and D['n']==36 and len(E)==203
    # Old K8 gives the normalised names A=6, B=7, spare=8.
    assert K([0,1]+list(range(4,10)))<=base
    assert all(e(u,v)in base for u,v in product((2,3),range(4,10)))
    assert {(0,2),(1,3),(2,3)}<=base
    modes={(a,b)for a,b in product((6,7,8),repeat=2)if a!=b and a!=6 and b!=7}
    assert modes=={(7,6),(7,8),(8,6)}
    for a,b in modes:
        c={0:6,1:7,2:a,3:b,4:0}
        # Disallowed equal alternative names leave only six colours on
        # the corresponding literal Hajós subgraph. Every mode loses.
        assert any(c[x]==c[y]and len({c[u],c[t],c[x]})==3 for I,(x,y,u,t)in D['roles'])
    w=D['word10']
    assert len(w)==36 and set(w)==set(range(10))and all(w[a]!=w[b]for a,b in E)
    print('exact 10, clique number 8, 36 vertices / 203 edges; biplanarity UNKNOWN')
if __name__=='__main__':main()
