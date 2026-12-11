"""Independent native replay for strictly stronger constraints across pivot blades."""
import json,itertools as I
from pathlib import Path
from rotation_replay import verify_pages,edge

def verify_word(w,n,E):
    assert len(w)==n and set(w)==set(range(9))
    assert all(w[u]!=w[v]for u,v in E)
def cert(d,E):
    r=tuple(d['reserve']);n=d['n'];q=d['rank9_before']
    assert r in E and q[r[0]]==q[r[1]]
    verify_word(q,n,E-{r})
    verify_word(d['word9'],n,E)
    return r
def main():
    D=json.loads(Path(__file__).with_name('certificate.json').read_text())
    for row in D:
        d,c=row['parent'],row['child'];E,F=verify_pages(d),verify_pages(c)
        r,u=cert(d,E),cert(c,F);n=d['n'];W=row['blocked_parent_word']
        verify_word(W,n,E)
        if row['kind']=='blade_fold':
            [nn,a,b],=c['actual_folds']
            assert nn==n and c['n']==n-1 and (a,b)not in E and a<b
            A={i for i,g in enumerate(d['structure'])if a in g['mapped'].values()}
            B={i for i,g in enumerate(d['structure'])if b in g['mapped'].values()}
            assert A and B and A.isdisjoint(B)
            f=lambda x:(a if x==b else x)-(x>b)
            assert F=={edge(f(s),f(t))for s,t in E}
            assert edge(*map(f,r))==u and W[a]!=W[b]
            print('genuine two-blade fold',n,len(E),'->',c['n'],len(F),'reserve',u)
        else:
            assert row['kind']=='rim_observer'
            U=c['four_rim'];S=c['support']
            assert len(set(U))==4 and len(set(S))==9 and set(U)<=set(S)
            assert all(edge(a,b)in E for a,b in I.combinations(U,2))
            assert r==u and set(r)<=set(U)
            assert c['n']==n+1 and F==E|{edge(v,n)for v in S}
            assert len({W[u]for u in S})==9
            print('native four-rim observer',n,len(E),'->',c['n'],len(F),'reserve',u)
if __name__=='__main__':
    main()
