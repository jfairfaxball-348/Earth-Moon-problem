"""Standalone native rotations, Hall orbit cuts, and corridor replay."""
import base64,gzip,json,itertools as I
from pathlib import Path
from rotation_replay import verify_pages,edge
def edges(P):return {edge(*f)for q in P for f in q}
def fine(W,E,n,k=9):return len(W)==n and all(0<=a<k for a in W)and all(W[a]!=W[b]for a,b in E)
def rank9(d):
    n=d['n'];K=d['clique'];E={edge(*e)for e in d['edges']};W=d['word'];assert fine(W,E,n)
    assert len(K)==8 and {edge(*e)for e in I.combinations(K,2)}<=E
    N=[set()for _ in range(n)]
    for u,v in E:N[u].add(v);N[v].add(u)
    choice=[255]*n
    for i,u in enumerate(K):
        choice[u]=0
        for v in N[u]:choice[v]&=~(1<<i)
    todo=set(range(n))-set(K)
    def rec():
        if not todo:return True
        v=min(todo,key=lambda u:(choice[u].bit_count(),-len(N[u]),u))
        p=choice[v]
        if not p:return False
        todo.remove(v)
        while p:
            b=p&-p;p^=b;z=[]
            for u in N[v]&todo:
                if choice[u]&b:choice[u]^=b;z.append(u)
            if rec():return True
            for u in z:choice[u]^=b
        todo.add(v)
        return False
    assert not rec()
    return E
def verify_hall(d):
    n=d['n'];E=verify_pages(d);P=edges(d['rank99_donor_base'])
    Q=rank9(d['donor']);assert Q<=P
    L=set(d['side_left']);R=set(d['side_right']);S=set(d['overlap'])
    assert not L&R and not (L|R)&S and L|R|S==set(range(n)) and len(S)==3
    assert not any((a in L and b in R)or(b in L and a in R)for a,b in P)
    A=[tuple(x)for x in d['added']]
    assert all(a in L and b in R for a,b in A)
    assert E==P|{edge(a,b)for a,b in A}
    w=d['words_pair'];assert fine(w,P,n)and {w[u]for u in S}=={0,1,2}
    assert {w[u]for u in L|S}=={w[u]for u in R|S}==set(range(9))
    F={(w[u],w[v])for u,v in A};assert all((c,c)not in F for c in range(3))
    feasible=[p for p in I.permutations(range(3,9)) if all((u,p[u-3])not in F for u in range(3,9))]
    assert not feasible and fine(d['ordinary_word9'],E,n)
    selected=[(u,v)for u,v in A if (w[u],w[v]) in set(map(tuple,d['required']))]
    assert {w[v]for u,v in selected}==set(range(3,9))
    assert len({u for u,v in selected})>=2
    print('native whole-palette orbit cut',n,len(E),len(A),len({u for u,v in selected}),len(feasible))
def verify_corridor(d):
    n=d['n'];E=verify_pages(d);B=verify_pages(dict(n=n,pages=d['original_pages'],rot=d['original_rot']))
    h=d['reserve_owner'];r=tuple(d['reserve']);assert r in {tuple(f)for f in d['pages'][h]}
    w=d['rank9_before'];assert w[r[0]]==w[r[1]]and fine(w,E-{r},n)
    assert fine(d['escape9'],E,n) and all(sum(u in f for f in E)>=9 for u in range(n))
    for c,J in d['routes'].items():
        assert [J[0],J[-1]]==list(r) and all(edge(x,y) in E-{r}for x,y in zip(J,J[1:]))
        assert [w[x]for x in J]==[int(c)if i%2 else w[r[0]]for i in range(len(J))]
    assert len(d['routes'])==8
    A=[set(v)for v in d['original_donor_groups']]
    assert [sum(set(f)<=G for f in B-E)for G in A]==d['donor_lost']
    assert d['donor_lost'].count(0)>=2
    for c in d['mouths']:
        h=c['owner'];g=tuple(c['edge']);F=set(map(tuple,d['original_pages'][h]));U=set(map(tuple,d['pages'][h]));W=list(map(tuple,c['cuts']))
        assert set(W)<=F-U and g in U-B
        L=c['face_boundaries'];assert len(L)==len(W)+1 and g[0] in L[0] and g[1] in L[-1]
        rot=d['original_rot'][h]
        for l in L:
            assert all(rot[b][(rot[b].index(a)-1)%len(rot[b])]==v for a,b,v in zip(l,l[1:]+l[:1],l[2:]+l[:2]))
        for j,f in enumerate(W):
            assert f in {edge(a,b)for a,b in zip(L[j],L[j][1:]+L[j][:1])}
            assert f in {edge(a,b)for a,b in zip(L[j+1],L[j+1][1:]+L[j+1][:1])}
        assert set(map(tuple,c['opened_edges']))==(F-set(W))|{g}
        verify_pages(dict(n=n,pages=[c['opened_edges'],[]],rot=[c['opened_rotation'],[[]for _ in range(n)]]))
        print('verified dual corridor',n,len(E),g,len(W))
if __name__=='__main__':
    D=json.loads(gzip.decompress(base64.b64decode(Path(__file__).with_name('certificate.json.gz.b64').read_bytes())))
    for v in D['hall']:verify_hall(v)
    verify_corridor(D['corridor'])
