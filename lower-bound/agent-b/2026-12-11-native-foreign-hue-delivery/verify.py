"""Replay every genuine lifted missing-hue receiver using standard library."""
from rotation_replay import edge,verify_pages
from pathlib import Path
import json,itertools as it

def proper(n,E,w):
    assert len(w)==n and all(type(a) is int and 0<=a<9 for a in w)
    assert all(w[a]!=w[b]for a,b in E)

def main():
    D=json.loads(Path(__file__).with_name('certificate.json').read_text())
    d=D['parent'];n=d['n'];E=verify_pages(d);r=tuple(d['reserve'])
    proper(n,E,d['word9']);proper(n,E-{r},d['rank9_before'])
    assert n==38 and len(E)==189 and r in E and d['rank9_before'][r[0]]==d['rank9_before'][r[1]]
    R={d['root'],*d['tails']};Q=set(d['clique']);F=set(d['foreign']);s,=d['cap']
    assert len(R)==4 and len(Q)==5 and len(F)==2 and F<R and len(R|Q|{s})==10
    assert {edge(a,b)for a,b in it.combinations(R,2)}<=E
    assert {edge(a,b)for a,b in it.combinations(Q,2)}<=E
    assert {edge(a,b)for a,b in it.product(R-F,Q)}<=E
    assert {edge(s,q)for q in R|Q}<=E
    K=set()
    for g in D['charts']:
        H=verify_pages(g);f,j,q=g['transfer'];S=R|(Q-{q})|{s}
        assert {f,j}==F and q in Q and q not in K and len(S)==9
        K.add(q)
        assert g['n']==n+1 and len(H)==198 and tuple(g['reserve'])==r
        assert g['receiver']==n and H==E|{edge(n,v)for v in S}
        w=g['source_word'];proper(n,E,w)
        assert w[f]==w[q] and all(w[j]!=w[v]for v in Q)
        assert len({w[a]for a in R|Q})==8 and len({w[a]for a in S})==9
        proper(n+1,H,g['word9']);p=g['rank9_before'];proper(n+1,H-{r},p)
        assert p[r[0]]==p[r[1]]
        # Exact scope: in ANY old nine-colouring with the sole foreign
        # hit at q, its single duplicate is in R, so removing q leaves
        # eight colours. The already present s is their unique missing
        # hue. Thus S is rainbow and the new receiver cannot extend.
        print('39/198',list(map(len,g['pages'])),'whole sole-hit-at-slot veto',q)
    assert K==Q
    # Five receivers are separate alternatives, never a claim of a joint fit.
    H={e for e in E if set(e)<=R|Q|{s}}
    assert len(H)>=35 and len(R|Q|{s})==10
    assert len(H)+9*len(Q)>6*(10+len(Q))-12
    print('Five simultaneous direct receivers exceed the two-planar Euler bound on their core.')


def gate_first(D):
    src=D['blade'];B=verify_pages(src);proper(src['n'],B,src['word9'])
    P=src['pivot'];G=src['guards'];T=src['sites']
    assert src['n']==16 and len(B)==78 and len(T)==len(G)==3
    assert set(it.combinations(sorted(T),2))<=B
    for v,Z in zip(T,G):
        C=sorted(Z+P)
        assert len(set(C))==8 and set(it.combinations(C,2))<=B
        assert all(edge(v,a) in B for a in Z)
    # In any assumed eight-colouring each site is restricted to the two
    # pivot hues, so the actual three-site triangle proves rank nine.
    for d in D['gate_first']:
        n=d['n'];H=verify_pages(d);r=tuple(d['reserve']);N=d['core_n']
        assert r in H
        proper(n,H,d['word9']);w=d['rank9_before'];proper(n,H-{r},w)
        assert w[r[0]]==w[r[1]]
        S=[set(map(tuple,P)) for P in d['core_pages']]
        assert not S[0]&S[1]
        assert [P&{g for g in H if max(g)<N}for P in map(lambda p:set(map(tuple,p)),d['pages'])]==S
        M=set.union(*S);ghost=set(map(tuple,d['ghost']));assert ghost<=M
        for P,rot in zip(S,d['ghost_page_rotations']):
            assert verify_pages(dict(n=N,pages=[sorted(P|ghost),[]],rot=[rot,[[]for _ in range(N)]]))==P|ghost
        D1=M.copy();common=set(range(N))
        assert len(d['grafts'])==2
        for a in d['grafts']:
            J={int(u):v for u,v in a['map'].items()}
            u,v=a['seam'];x,y=a['port']
            assert set(J)==set(range(src['n'])) and len(set(J.values()))==src['n']
            assert [J[u],J[v]]==[x,y] and edge(u,v) in B and edge(x,y) in ghost
            assert set(J.values())&common=={x,y}
            common|=set(J.values());D1|={edge(J[x],J[y])for x,y in B}
        assert common==set(range(n)) and D1==H
        R=set(d['R']);Q=set(d['Q']);F=set(d['foreign']);t=d['cap']
        assert len(R)==4 and len(Q)==5 and len(F)==2 and F<R and len(R|Q|{t})==10
        assert set(it.combinations(sorted(R),2))|set(it.combinations(sorted(Q),2))<=M
        assert {edge(u,v)for u,v in it.product(R-F,Q)}<=M
        assert {edge(t,v)for v in R|Q}<=M
        K=set();N0=H.copy();temp={}
        for v,q,L in d['detectors']:
            assert q in Q and q not in K and set(L)==R|(Q-{q})|{t}
            edges={edge(u,v)for u in L}
            assert {g for g in H if v in g}==edges
            N0-=edges;K.add(q);temp[v]=q
        seen=set()
        for t1 in d['controls']:
            f,g,q,p=(t1[k]for k in ('foreign','other','slot','observer'))
            assert {f,g}==F and temp[p]==q and (f,q)not in seen
            seen.add((f,q));v=t1['old_word'];proper(n,N0,v)
            assert v[f]==v[q] and all(v[g]!=v[u]for u in Q)
        assert {q for f,q in seen}==K
        forced=d['unconditional_foreign']
        if forced is not None:
            assert forced in F
            other,=F-{forced}
            assert {q for q in Q if edge(q,other)not in H}==K
            assert (other,min(K)) in seen and all((other,q)in seen for q in K)
            # If forced were absent, the original observer requires sole
            # membership by other. All its actual sites are vetoed.
        print('mounted',n,len(H),'receivers',sorted(K),'foreign necessarily delivered',forced)

if __name__=='__main__':
    main()
    gate_first(json.loads(Path(__file__).with_name('certificate.json').read_text()))
