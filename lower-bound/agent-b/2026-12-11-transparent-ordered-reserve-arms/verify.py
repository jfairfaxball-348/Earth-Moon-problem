"""Replay exact ordered transparent-arm extensions of the literal reserved-tail fans."""
import json
from pathlib import Path
from rotation_replay import verify_pages,edge

def word(n,E,w):
    assert len(w)==n and set(w)==set(range(9))
    assert all(w[a]!=w[b]for a,b in E)

def main():
    D=json.loads(Path(__file__).with_name('certificate.json').read_text())
    for d in D:
        b,g=d['base'],d['grown'];m=b['n'];n=g['n'];x=b['free_tail'];y=b['strong_tail'];r=tuple(b['reserve'])
        assert tuple(g['reserve'])==edge(x,y)==r
        E=verify_pages(b);E1=verify_pages(g);E0=set(map(tuple,d['original_edges']))
        assert {p for p in E if x not in p}=={p for p in E0 if x not in p}
        assert r in E<=E1
        N={v for v in range(m)if v not in (x,y) and edge(x,v) in E}
        assert N==set(b['replacement_guards'])
        assert all(edge(y,v)in E for v in N)
        for G in b['guards']:
            assert not set(G)<=N
        X=E.copy()
        for k,(z,observers) in enumerate(g['extra_proxies'],m):
            assert z==k and len(observers)==len(set(observers))==9
            assert all(0<=u<k for u in observers) and {x,y}<=set(observers)
            X|={edge(u,z)for u in observers}
        assert X==E1 and n==m+len(g['extra_proxies'])
        for G,V in [(b,E),(g,E1)]:
            word(G['n'],V,G['word9'])
            word(G['n'],V-{r},G['rank9_before'])
            assert G['rank9_before'][x]==G['rank9_before'][y]
        status=[]
        for w in d['omission_words']:
            word(n,E1,w)
            absent=[set(range(9))-{w[y]}-{w[v]for v in h}for h in b['guards']]
            assert all(len(a)==1 for a in absent)
            status.append(absent[0]==absent[1])
        assert status==[True,False]
        print(d['source_index'],m,len(E),'->',n,len(E1),'actual protected reserve',r,'arms',n-m,'both 9 modes')

if __name__=='__main__':
    main()
