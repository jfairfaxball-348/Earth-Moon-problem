"""Independently replay the native charts and Agent A's labelled exterior reduction."""
from pathlib import Path
import base64,gzip,itertools as it,json,runpy
import networkx as nx
P=Path(__file__).resolve().parent
U=runpy.run_path(str(P/'palette.py'));e,es,cli,join,colour,sheets=map(U.get,('edge','es','cli','join_pentagon','colour','sheets'))
old=P.parent/'2026-12-07-guard-the-compact-overlap-with-an-existing-contact'/'transplant-and-fork.json.gz.b64'
old_bundle=json.loads(gzip.decompress(base64.b64decode(old.read_text())))
z,A,C=old_bundle['transplants'][0]
def correction(z,A,C):
    q=z['target'];E=es(q['edges']);U['draw'](z,E)
    R=set(range(10));p=10;t=11;x=0
    qmap={int(i):v for i,v in q['q_map'].items()};pmap={int(i):v for i,v in q['p_map'].items()}
    assert pmap[11]==p and pmap[12]==x and qmap[0]==t
    base=es(f for W in C['pages']for f in W);D={e(qmap[i],qmap[j])for i,j in base};m=set(qmap.values())
    assert len(D)==59 and D<=E
    join(base,range(1,12),6)
    h={qmap[i]for i in C['residuals']};out=E-D
    assert all(not(set(f)&(m-{t,*h}))for f in out)
    for j in C['residuals']:
        W=base|{e(0,j)};K=nx.Graph(W)
        if any(len(s)==9 for s in nx.find_cliques(K)):continue
        Q={v for v,d in K.degree if d==11};F={v for v,d in K.degree if d==10}
        V=set(range(12))-(Q|F)
        assert len(Q)==5 and len(F)==2 and len(V)==5
        T=K.subgraph(V)
        assert nx.is_connected(T) and all(d==2 for _,d in T.degree)
        assert W==(cli(Q|F)-{e(*F)})|es(T.edges)|{e(a,b)for a,b in it.product(Q|F,V)}
    first={e(pmap[i],pmap[j])for i,j in A['edges']}
    assert first<=out and e(p,x)not in E
    assert set(pmap.values())&(R|{p,t}|h)=={p,x}
    for k in h:
        induced={(t if a==k else a,t if b==k else b)for a,b in out if not set((a,b))&(h-{k})}
        induced=es(induced)|{e(p,x)}
        join(induced,range(12),7)
    first_fold=es((p if a==x else a,p if b==x else b)for a,b in first)
    assert any(len(W)==9 for W in nx.find_cliques(nx.Graph(first_fold)))
    print('labelled exterior reduction for the specific 34/184 transplant verified')
def guarded(x,compact):
    n=x['n']; E=es(x['edges']);J=x['map'];W=list(map(es,x['pages']))
    colour(n,E,x['ten'],10);sheets(len(J),*W)
    assert len(E)==sum(map(len,W)) and E=={e(J[u],J[v])for U0 in W for u,v in U0}
    colour(len(J),set.union(*W),x['nine'],9)
    p,t=x['p'],x['q'];R=set(range(10));b=x['guard'];join(E,R,5)
    C={int(u):v for u,v in x['p_map'].items()};D={int(u):v for u,v in x['q_map'].items()}
    A=es(x['first_chart']['edges']);B=es(f for W0 in compact['pages']for f in W0)
    join(A,range(11),6);join(B,range(1,12),6)
    assert {e(C[i],C[j])for i,j in A}|{e(D[i],D[j])for i,j in B}<=E and e(p,t)in E
    assert set(D.values())&R=={b} and e(t,b)in E and C[11]==p and D[0]==t
    for g,F,L in [(p,{C[u]for u in x['first_chart']['omit']},{C[u]for u in range(11)}),(t,{D[u]for u in compact['residuals']},{D[u]for u in range(1,12)})]:
        assert all(e(g,v)in E for v in L-F)
        assert all(e(g,v)in E or all(e(v,u)in E for u in F)for v in R)
    assert all(J.count(v)==1 for v in [p,t,b,*[C[u]for u in x['first_chart']['omit']]])
    print('independently replayed A guarded source',n,len(E),len(J),list(map(len,W)))
def quiet(z):
    original=P.parent/'2026-12-07-draw-a-k8-free-quiet-equality-donor'
    runpy.run_path(str(original/'check.py'))
    d=json.loads((original/'actual-split-K8-free-D20-98.json').read_text())
    E=es(z['edges']);n=z['n'];A,B=map(es,z['pages']);c=z['ordinary_colouring9']
    assert n==21 and E==A|B and {f for f in E if max(f)<20}==es(d['edges_part1']+d['edges_part2'])
    assert {u for u in range(20)if e(u,20)not in E}==set(z['omit'])
    sheets(n,A,B);colour(n,E,c,9)
    print('roomier native exact-nine row with high-coverage probe',n,len(E),list(map(len,(A,B))),len(z['omit']))
if __name__=='__main__':
    a=json.loads(gzip.decompress(base64.b64decode((P/'guard-and-quiet-body.json.gz.b64').read_text())))
    correction(z,A,C)
    for x in a['guarded']:guarded(x,C)
    for x in a['quiet']:quiet(x)
    for x in a['fork']:U['direct'](x)
