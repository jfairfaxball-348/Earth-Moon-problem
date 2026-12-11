"""Pure replay of the actual degree-eight exporter followed by a transparent scorer."""
from pathlib import Path
import json
from rotation_replay import verify_pages,edge

def proper(w,n,E):
    assert len(w)==n and set(w)==set(range(9))
    assert all(w[a]!=w[b]for a,b in E)

def main():
    D=json.loads(Path(__file__).with_name('certificate.json').read_text())
    for d in D:
        b,c=d['base'],d['extended'];n=b['n'];E=verify_pages(b);F=verify_pages(c)
        x=b['free_tail'];y=b['strong_tail'];r=tuple(b['reserve']);G=set(sum(b['guards'],[]))
        z,T,S=c['exporter_history'][0]
        assert z==n and c['n']==n+2 and r==tuple(c['reserve'])==edge(x,y) and r in E
        assert len(T)==len(set(T))==8 and set(T)<=(G|{y}) and y in T
        assert len(S)==len(set(S))==9 and set(S)<=set(range(n+1)) and {x,y,z}<=set(S)
        assert F==E|{edge(a,z)for a in T}|{edge(a,z+1)for a in S}
        for g,H in ((b,E),(c,F)):
            proper(g['word9'],g['n'],H)
            proper(g['rank9_before'],g['n'],H-{r})
            assert g['rank9_before'][x]==g['rank9_before'][y]
        q=c['target_hard_word'];proper(q,n,E)
        missing=set(range(9))-{q[a]for a in T}
        assert len(missing)==1 and q[x] not in missing
        Q=q+[next(iter(missing))]
        assert len({Q[a]for a in S})==9
        C0={q[y]}|{q[a]for a in G}
        assert len(C0)==8 and C0|missing==set(range(9))
        w=d['hard_guard_word'];proper(w,n,E)
        assert len({w[a]for a in G|{x,y}})==8
        C=G|{x,y};assert len(C)==14
        slack=6*len(C)-12-sum(set(f)<=C for f in E)
        assert slack//3==3
        print(n,len(E),'->',n+2,len(F),'physical reserve',r,'forced export',missing,'guard-only proxy cap',slack//3,'proper nine still present')
if __name__=='__main__':
    main()
