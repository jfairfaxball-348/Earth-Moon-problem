from pathlib import Path
import itertools as it
import json
from rotation_replay import edge,verify_pages

def word(n,E,w):
    assert len(w)==n and all(type(x) is int and 0<=x<9 for x in w)
    assert all(w[a]!=w[b]for a,b in E)

def main():
    data=json.loads(Path(__file__).with_name('certificate.json').read_text())
    blade=data['blade'];B=verify_pages(blade);word(blade['n'],B,blade['word9'])
    assert blade['n']==16 and len(B)==78
    assert set(it.combinations(sorted(blade['sites']),2))<=B
    for v,A in zip(blade['sites'],blade['guards']):
        U=sorted(set(A)|set(blade['pivot']))
        assert len(U)==8 and len(A)==6
        assert set(it.combinations(U,2))<=B and all(edge(v,u)in B for u in A)
    for g in data['graphs']:
        n=g['n'];E=verify_pages(g);r=tuple(g['reserve']);N=g['core_n']
        assert r in E
        w=g['rank9_before'];word(n,E-{r},w);word(n,E,g['word9'])
        assert w[r[0]]==w[r[1]]
        R=set(g['rim']);Q=set(g['bank']);F=set(g['foreign']);t=g['old_cap']
        assert len(R)+len(Q)==9 and len(R|Q|{t})==10 and F<R
        M={u for u in E if max(u)<N}
        assert set(it.combinations(sorted(R),2))|set(it.combinations(sorted(Q),2))<=M
        assert {edge(a,b)for a,b in it.product(R-F,Q)}<=M
        assert {edge(t,a)for a in R|Q}<=M
        A=[set(map(tuple,p))for p in g['core_pages']];G=set(map(tuple,g['ghost']))
        assert A[0]|A[1]==M and not A[0]&A[1] and G<=M
        for P,rot in zip(A,g['ghost_rot']):
            assert verify_pages(dict(n=N,pages=[sorted(P|G),[]],rot=[rot,[[]for _ in range(N)]]))==P|G
        touched=set(range(N));D=set(M)
        assert len(g['grafts'])==2
        for d in g['grafts']:
            K={int(a):b for a,b in d['map'].items()};u,v=d['seam'];x,y=d['port']
            assert [K[u],K[v]]==[x,y] and edge(u,v) in B and edge(x,y) in G
            assert set(K)==set(range(16)) and len(set(K.values()))==16
            assert set(K.values())&touched=={x,y}
            touched|=set(K.values());D|={edge(K[a],K[b])for a,b in B}
        assert D==E and touched==set(range(n))
        if g['kind'] in ('clique','typed'):
            W=set(g['watch']);S=R|(Q-W)|{t};U=set(g['receiver_clique']);k=len(W)
            assert len(U)==k and k in (2,3) and S.isdisjoint(U)
            assert set(g['support'])==S and not (R|Q|{t})&U
            assert {p for p in E if set(p)&U}==set(it.combinations(sorted(U),2))|{edge(a,v)for a,v in it.product(S,U)}
            P={(f,q)for f,q in it.product(F,Q-W)if edge(f,q)not in M}
            if g['kind']=='typed':
                assert P=={tuple(a)for a in g['exact_pairs']} and len(P)==2
                assert len({a for a,b in P})==len({b for a,b in P})==2
                found=set()
                for a,b,witness in g['pair_witnesses']:
                    word(n,E,witness)
                    assert {(u,v)for u,v in P if witness[u]==witness[v]}=={(a,b)}
                    found.add((a,b))
                assert found==P
            else:
                assert P=={tuple(a)for a in g['outside_pairs']}
            # If j foreign hits lie outside W, the common observation set
            # uses exactly 10-k-j colours, including the old cap's hue.
            # K_k extends iff k-1+j >= k.
            print('adjacent group',n,len(E),'actual test slots',sorted(Q-W),'possible named hits',sorted(P))
        else:
            U=set()
            for v,q,S in g['detectors']:
                assert set(S)==R|(Q-{q})|{t} and q not in U
                assert {p for p in E if v in p}=={edge(v,a)for a in S}
                U.add(q)
            assert len(R)==5 and len(F)==3 and len(Q-U)==1
            print('five-rim chart',n,len(E),'only remaining sole-hit slot',sorted(Q-U))
if __name__=='__main__':
    main()
