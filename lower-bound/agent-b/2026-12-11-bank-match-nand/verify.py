from pathlib import Path
import json,itertools as it
from rotation_replay import verify_pages
from donor_replay import dproof,edge,es,clique,word

def main():
    D=json.loads(Path(__file__).with_name('certificate.json').read_text())
    B=dproof(D['source'])
    old=es(D['old_core'])
    for d in D['graphs']:
        n=d['n'];E=verify_pages(d);N=d['core_n'];r=tuple(d['reserve'])
        R=set(d['rim']);Q=set(d['bank']);T=set(d['reference_triangle'])
        x,y=d['observers'];m,f,q=d['target']
        assert n==68 and len(E)==329 and N==14 and r==edge(x,y) and r in E
        assert len(R)==5 and len(Q)==4 and len(T)==3 and len(R|Q|T)==12
        assert old==clique(R)|clique(Q)|clique(T)|{edge(a,b)for a,b in it.product(R|Q,T)}
        assert m in R and f in R-{m} and q in Q and {x,y}=={12,13}
        X=set(T|Q|{m});Y=set(T|(R-{f})|{q});assert list(map(set,d['supports']))==[X,Y]
        C=old|{edge(x,v)for v in X}|{edge(y,v)for v in Y}|{r}
        assert C=={g for g in E if max(g)<N}==set.union(*map(es,d['core_pages']))
        D1=C.copy();S=set(range(N));assert len(d['grafts'])==2
        for G in d['grafts']:
            M={int(u):v for u,v in G['map'].items()};u,v=G['seam'];a,b=G['port']
            assert [M[u],M[v]]==[a,b] and edge(u,v)in B and set(M)==set(range(29))
            assert len(set(M.values()))==29 and set(M.values())&S=={a,b}
            S|=set(M.values());D1|={edge(M[a],M[b])for a,b in B}
        assert D1==E and S==set(range(n))
        before=d['rank9_before'];word(n,before,E-{r});assert before[x]==before[y]
        word(n,d['word9'],E)
        w=d['old_four_hit_witness'];word(n,w,E-{r});assert w[x]==w[y]
        qh={w[v]for v in Q};rh={w[v]for v in R}
        assert len(qh&rh)==4 and w[m]not in qh and w[q]==w[f]
        assert {w[v]for v in X}=={w[v]for v in Y} and len({w[v]for v in X})==8
        w=d['three_hit_veto_word'];word(n,w,E-{r});assert w[x]==w[y]==w[f]
        qh={w[v]for v in Q};rh={w[v]for v in R}
        assert len(qh&rh)==3 and rh-qh=={w[m],w[f]} and qh-rh=={w[q]}
        w=d['three_hit_surviving_word'];word(n,w,E);assert len({w[v]for v in Q}&{w[v]for v in R})==3
        print('68/329: both labelled closed branches replay, ordinary nine still possible; named roles',d['target'])

def nand(D):
    B=dproof(D['source'])
    for d in D['nand']:
        n=d['n'];E=verify_pages(d);N=d['core_n'];r=tuple(d['reserve'])
        R=set(d['rim']);Q=set(d['bank']);T=set(d['reference_triangle']);n0=d['fixed_forbidden_name']
        assert N==14 and n==68 and len(E)==333 and r==(12,13)
        assert R==set(range(5)) and Q==set(range(5,9)) and T==set(range(9,12)) and n0==0
        O=clique(R)|clique(Q)|clique(T)|{edge(t,u)for t,u in it.product(T,R|Q)}|{edge(n0,q)for q in Q}
        V=es(d['core_pages'][0])|es(d['core_pages'][1])
        P=d['checked_pairs'];assert len(P)==2 and len({f for f,q in P})==len({q for f,q in P})==2
        assert all(f in R-{n0} and q in Q for f,q in P)
        A=[T|{n0,f}|(Q-{q})for f,q in P]
        assert list(map(set,d['observer_supports']))==A
        assert V==O|{r}|{edge(a,u)for a,S in enumerate(A,12)for u in S}
        assert V=={p for p in E if max(p)<N}
        H=V.copy();Z=set(range(N))
        for p in d['grafts']:
            J={int(u):v for u,v in p['map'].items()};a,b=p['seam'];x,y=p['port']
            assert [J[a],J[b]]==[x,y] and edge(a,b)in B and edge(x,y)in V
            assert set(J)==set(range(29)) and len(set(J.values()))==29 and set(J.values())&Z=={x,y}
            Z|=set(J.values());H|={edge(J[a],J[b])for a,b in B}
        assert H==E and Z==set(range(n))
        states=set()
        for q in it.permutations(range(1,6),4):
            w=list(range(5))+list(q)+[6,7,8]
            assert all(w[u]!=w[v]for u,v in O)
            mask=sum(1<<i for i,(u,v) in enumerate(P)if w[u]==w[v])
            lists=[set(range(9))-{w[u]for u in S}for S in A]
            assert any(x!=y for x,y in it.product(*lists))==(mask!=3)
            states.add(mask)
        assert states=={0,1,2,3}
        for i,w in enumerate(d['phase_words']):
            word(n,w,E-{r}if i==3 else E)
            assert sum(1<<j for j,(u,v)in enumerate(P)if w[u]==w[v])==i
            if i==3:assert w[r[0]]==w[r[1]]
        print('68/333 exact NAND of two actual matches:',P)

if __name__=='__main__':
    main()
    nand(json.loads(Path(__file__).with_name('certificate.json').read_text()))
