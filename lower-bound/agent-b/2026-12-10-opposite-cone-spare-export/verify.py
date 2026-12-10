from collections import Counter
from itertools import combinations
from pathlib import Path
import json
from rotation import rotation, e

D=json.loads(Path(__file__).with_name('certificate.json').read_text())
def pages(d):
    Q=[set(map(tuple,p)) for p in d['pages']]
    assert not Q[0]&Q[1]
    for p,r in zip(Q,d['rot'],strict=True):
        assert len(r)==d['n']
        rotation(r,p)
    return Q
def words(n,Q,C,k):
    assert {e(u,v) for u,v in combinations(C,2)}<=Q
    assert len(set(C))==8
    N=[{u if v==x else v for u,v in Q if x in (u,v)}for x in range(n)]
    w=[-1]*n
    for c,x in enumerate(C):w[x]=c
    order=sorted(set(range(n))-set(C),key=lambda v:(-len(N[v]&set(C)),-len(N[v]),v))
    def visit(j):
        if j==len(order):
            yield tuple(w)
            return
        x=order[j]
        for c in set(range(k))-{w[y] for y in N[x]}:
            w[x]=c
            yield from visit(j+1)
            w[x]=-1
    return visit(0)
def m(w,ports):
    return sum((w[u]==w[v])<<j for j,(u,v) in enumerate(ports))
def proper(w,k,n,E):
    assert len(w)==n and set(w)<=set(range(k)) and all(w[u]!=w[v]for u,v in E)
ports=[[11,13],[2,14]]
base=D['base'];P=pages(base);F=P[0]|P[1]
assert base['n']==15 and len(F)==66
assert base['flags']==[[2,11],[2,12]]+ports
assert Counter(m(w,base['flags'])for w in words(15,F,base['clique'],9))=={int(k):v for k,v in base['counts'].items()}
assert set(map(int,base['counts']))==set(range(16))-{12}
assert Counter(m(w,ports)for w in words(15,F,base['clique'],8))=={0:320}
for T in (D['export'],D['veto']):
    Q=pages(T); E=Q[0]|Q[1]
    assert all(p<=q for p,q in zip(P,Q,strict=True))
    hs=[]
    for f,(h,rot) in zip(ports,T['ghosts'],strict=True):
        assert tuple(f) not in E
        assert len(rot)==T['n']
        rotation(rot,Q[h]|{tuple(f)})
        hs.append(h)
    assert hs==[1,0]
    proper(T['proper8'],8,T['n'],E)
    if T is D['export']:
        assert T['n']==23 and list(map(len,Q))==[52,55]
        shell=set(map(tuple,T['shell']))
        assert E==F|shell and not shell&F
        cl=set(range(15,23))
        assert shell==set(combinations(sorted(cl),2))|{e(u,v)for u in (11,12)for v in (15,21,22)}|{e(2,v)for v in cl-{15}}
        for p,q in zip(P,Q,strict=True):
            assert len({u for a in q-p for u in a} & {u for a in p for u in a})<=1
        # The core of the thin A shell uses eight distinct hues.
        # R sees all of them except the hue at 15. If ever a guard equals
        # R, R cannot have the hue at 15: each guard sees site 15.
        expected=set(range(16,32))-{28}|{0,4,8}
        assert set(map(int,T['words']))==expected
        for k,w in T['words'].items():
            proper(w,9,23,E)
            assert int(k)==m(w,base['flags'])+16*(w[2]!=w[15])
        print('native opposite-cone spare export',len(E),len(expected),'exact masks, two open aliases')
    else:
        assert T['n']==15 and list(map(len,Q))==[34,34]
        assert T['ports']==ports
        for h,(p,q) in enumerate(zip(P,Q,strict=True)):
            assert q-p=={tuple(f)for j,f in T['added']if h==j}
        assert {tuple(f) for h,f in T['added']}=={(2,11),(2,12)}
        for k in (8,9):
            H=Counter(m(w,ports)for w in words(15,E,T['clique'],k))
            assert H=={int(j):v for j,v in T['counts'][str(k)].items()}
            assert set(H)==({0} if k==8 else {0,1,2})
            terminal=set()
            for w in words(15,E,T['clique'],k):
                d={}
                terminal.add(tuple(d.setdefault(w[v],len(d))for v in (2,11,13,14)))
            assert terminal=={tuple(t) for t,w in T['orbits'][str(k)]}
            for part,w in T['orbits'][str(k)]:
                proper(w,k,15,E)
                d={}
                assert tuple(d.setdefault(w[v],len(d))for v in (2,11,13,14))==tuple(part)
        print('native direct NAND',len(E),'two opposite open aliases')
