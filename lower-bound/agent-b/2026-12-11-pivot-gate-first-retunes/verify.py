"""Replay newly interacting native nine-colour controls assembled in two ways."""
from pathlib import Path
import json,itertools as I
from rotation_replay import verify_pages,edge

def cert(d,E):
    r=tuple(d['reserve']);b=d['rank9_before'];w=d['word9'];n=d['n']
    assert r in E and len(w)==len(b)==n and set(w)==set(b)==set(range(9))
    assert b[r[0]]==b[r[1]]
    assert all(b[u]!=b[v]for u,v in E-{r})
    assert all(w[u]!=w[v]for u,v in E)
    return r

def main():
    Q=json.loads(Path(__file__).with_name('certificate.json').read_text())
    E=verify_pages(Q['pivot_source'])
    for d in Q['gate_first']:
        S=d['gate'];old=verify_pages(S);b=d['base'];c=d['fold']
        D=verify_pages(b);F=verify_pages(c);r=cert(b,D);r1=cert(c,F)
        L=set(range(S['n']));X=old.copy()
        for m in b['donor_blade_maps']:
            z={int(v):u for v,u in m['map'].items()}
            assert len(set(z.values()))==len(z)==Q['pivot_source']['n']
            assert sorted(z)==list(range(Q['pivot_source']['n']))
            assert len(set(z.values())&L)==2
            assert {z[v]for v in m['seam']}<=set(b['actual_light_ports'])
            x={edge(z[u],z[v])for u,v in E};X|=x;L|=set(z.values())
        assert X==D
        a,v=c['real_input_fold']
        assert a<v and (a,v)not in D
        f=lambda u:(a if u==v else u)-(u>v)
        assert edge(*map(f,r))==r1 and F=={edge(f(x),f(y))for x,y in D}
        C=d['blocked_outside_word'];U={f(u)for u in S['receiver']}
        if C is not None:
            assert len(C)==c['n'] and all(C[u]!=C[v]for u,v in F if {u,v}.isdisjoint(U))
            H=[f(v)for v in b['heavy_ports']];L=[f(v)for v in b['actual_light_ports']]
            assert len({C[v]for v in L})==len(H)==len(L) and all(C[u]==C[v]for u,v in zip(H,L))
            assert len(U)+len(L)==10
            assert all(edge(a,b)in F for a,b in I.combinations(U,2))
            assert all(set(C[v]for v in L)<={C[v]for v in L+H if edge(u,v)in F}for u in U)
            # Each member of a k-clique loses the same t colours; k+t=10.
        print('actual gate-first graft then fold',b['n'],len(D),'->',c['n'],len(F),'joint marked veto',C is not None)
    for row in Q['guard_retunes']:
        b=row['base'];d=row['derived'];D,F=verify_pages(b),verify_pages(d)
        assert cert(b,D)==cert(d,F);r=tuple(d['reserve']);U=d['retuned_guard']
        assert len(U)==6 and all(edge(a,b)in D for a,b in I.combinations(U,2))
        assert F==D|set(map(tuple,d['retune_edges']))
        for w in d['blocked_parent_words']:
            assert len(w)==b['n'] and all(w[a]!=w[v]for a,v in D)
            M=[{w[v]for v in range(len(w))if v not in U and edge(u,v)in F}for u in U]
            assert len(set.intersection(*M))>=4
            # At least four common exclusions leave at most five hues for the six-clique.
        print('actual reuse of the literal six-clique',d['n'],len(D),'->',len(F),'reserve',r)
if __name__=='__main__':
    main()
