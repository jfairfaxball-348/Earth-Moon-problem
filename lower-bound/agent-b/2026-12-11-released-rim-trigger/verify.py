"""Replay released rim ports, exact nine-colour signal modes, and any drawn routes."""
from pathlib import Path
from itertools import combinations
import json
from rotation_replay import edge as E,verify_pages
def col(F,w,n):
    assert len(w)==n and all(w[a]!=w[b]for a,b in F)
def check_base(d):
    F=verify_pages(d);assert d['n']==13 and len(F)==57
    a,b,x,u=5,9,0,12;t=d['released'];V=set(range(11));P=d['path']
    assert t in {6,7,8,10} and set(P)=={6,7,8,9,10}-{t}
    assert {i for i in V if E(i,u)not in F}=={a,b,t}
    assert E(a,x)not in F
    old=(F&set(combinations(sorted(V),2)))|{E(a,x)}
    K={v for v in V if all(E(v,z)in old for z in V-{v})};R=V-K
    assert K==set(range(6)) and len(R)==5
    assert all(sum(E(v,z)in old for z in R-{v})==2 for v in R)
    assert old&set(combinations(sorted(P),2))=={E(i,j)for i,j in zip(P,P[1:])}
    flags=[E(x,a),E(P[0],P[2]),E(P[1],P[3]),E(t,u),E(a,u),E(b,u)]
    assert flags==[tuple(e)for e in d['ports']]
    # In the active subcase (last two bits off), if base-hinge ends differ
    # then body's rank is nine; its unique vertex with the outlet hue is t.
    # The remaining path uses the other two rim hues, so all three bits are on.
    modes={i for i in range(16) if i&1 or i==14}
    assert modes=={int(x)for x in d['active']}
    for i,w in d['active'].items():
        col(F,w,13)
        assert len(set(w))<=9 and int(i)==sum((w[a]==w[b])<<k for k,(a,b)in enumerate(flags))
    # The old K5 + C5 after omitting x needs eight; extend a proper 8-colouring
    # by giving x=a, colouring b singleton on the ring, and u=b.
    R2=R-{b};Q={e for e in old if set(e)<=R2}
    path=[min(v for v in R2 if sum(v in e for e in Q)==1)]
    while len(path)<4:path.append(next(v for v in R2-set(path)if E(path[-1],v)in Q))
    w=[None]*13 # use five distinct clique hues
    for v,h in zip([0,1,2,3,4,5],[0,1,2,3,4,0]):w[v]=h
    for j,v in enumerate(path):w[v]=5+j%2
    w[b]=w[u]=7;w[11]=0
    col(F,w,13);assert len(set(w))==8
    print('literal 12/57, exact eight, released',t,'and exact nine-colour active flags',sorted(modes))
    return F
def main():
    z=json.loads(Path(__file__).with_name('certificate.json').read_text());B={d['released']:check_base(d)for d in z['bases']}
    for d in z.get('dual',[]):
        F=verify_pages(d);assert F==B[d['removed']]
        p=[{tuple(e)for e in r}for r in d['pages']]
        q=[{tuple(e)for e in r}for r in d['formal_0']['pages']]
        assert q==[p[0]|{(5,9),(5,12),(9,12)},p[1]]
        # Formal ab belongs to both sheets and is deliberately counted once in the base.
        for j in (0,1):
            q1=[list(x)for x in q[j]]; Q=dict(n=13,pages=[q1,[]],rot=[d['formal_0']['rot'][j],[[]for _ in range(13)]])
            verify_pages(Q)
        print('native simultaneous dual-root routes for rim release',d['removed'])
    for d in z.get('double',[]):
        F=verify_pages(d);a,b,x,u=5,9,0,12
        S=set(d['released']);e=tuple(d['guard'])
        assert len(F)==57 and len(S)==2 and E(*S)in F
        assert F-{e}==B[min(S)]-{E(u,max(S))}
        rim=set(range(6,11))
        for t in S:
            R=rim-{t};Q={f for f in F-{e} if set(f)<=R}
            w=[next(v for v in sorted(R)if sum(v in f for f in Q)==1)]
            while len(w)<4:
                w.append(next(v for v in R-set(w)if E(v,w[-1])in Q))
            assert e in {E(w[0],w[2]),E(w[1],w[3])}
        col(F,d['word9'],13);assert len(set(d['word9']))<=9
        w=d['activation_words']['1'];col(F,w,13);assert len(set(w))<=9
        assert w[x]==w[a] and w[u] not in {w[a],w[b]}
        print('real 12/57 guarded two-spoke release',sorted(S),'using rim guard',e)
    for g in z.get('guarded',[]):
        F=verify_pages(g);t=g['t'];e=tuple(g['guard']);assert F==B[t]|{e} and len(F)==58
        col(F,g['word9'],13)
        assert e in {tuple(f) for d in z['bases']if d['released']==t for f in d['ports'][1:3]}
        print('real guard drawn at',e,'after release',t)
    d=z['compact'];F=verify_pages(d);a,b,x,u=d['roles']
    assert d['n']==10 and len(F)==42
    V=set(range(10))-{u};K=set(combinations(sorted(V),2))
    assert F&K==K-{E(a,x)}
    assert {v for v in V if E(u,v) not in F}=={a,b}
    w=d['active_word'];col(F,w,10)
    assert w[a]==w[x] and w[u] not in {w[a],w[b]}
    expected={0,1,2,4,5,6}
    for d in z['mixed']:
        H=verify_pages(d);n=d['n'];r,c=(b,a)if d['configuration'][0]else(a,b)
        v,y=d['A_flags'];e=tuple(d['edge']);W=set(d['old_A_vertices'])
        assert n==21 and len(H)==102 and H&set(combinations(range(10),2))==F
        assert W&set(range(10))=={r} and c not in W and v not in W
        C=set(combinations(sorted(W),2))
        assert len(W)==11 and E(r,y) not in H
        J=(H&C)|{E(r,y)}
        S={j for j in W if all(E(j,k)in J for k in W-{j})}
        assert len(S)==6 and all(sum(E(j,k)in J for k in W-S-{j})==2 for j in W-S)
        assert all(E(v,j)in H or E(c,j)in H for j in W)
        assert e in H and e in {E(u,y),E(x,y)} and e in {tuple(f)for f in d['pages'][d['bridge_page']]}
        assert not any(any(t not in range(n) for t in f)for f in H)
        for name,H1 in [('modes_without',H-{e}),('modes_with',H)]:
            W1=expected-{5} if name=='modes_with' and e==E(u,y) and r==a else expected
            assert {int(k)for k,w in d[name].items()if w is not None}==W1
            for k,w in d[name].items():
                if w is None:continue
                col(H1,w,n)
                assert len(set(w))<=9
                assert int(k)==(w[a]==w[u])+2*(w[b]==w[u])+4*(w[c]==w[v])
        # If A's outlet = control, the restored old body cannot avoid their
        # shared colour. Thus y=r, so (when r=a) connecting y to u forbids bit 5.
        print('native 21/102 mixed chart; excluded modes',sorted(expected-W1))
if __name__=='__main__':main()
