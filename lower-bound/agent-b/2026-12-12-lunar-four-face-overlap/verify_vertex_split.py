"""Check general native opposite-isolate vertex-split sources and actual overlaps."""
from functools import lru_cache
from itertools import combinations,product
from verify import edge,edges,chart,rank_nine_source,join_cycle
K=lambda V:set(combinations(sorted(V),2))

def old_rank9(d):
    E=chart({**d,'word9':d.get('word9',d.get('word'))})
    n=d['n']
    if n==38:
        assert E==rank_nine_source({**d['source'],'n':n},original=True)
    elif n==12:
        F=K(range(n))-E
        assert all(K(t)-F for t in combinations(range(n),3))
        # All feasible colour classes have size at most two; maximize pairs.
        @lru_cache(None)
        def mt(V):
            if not V:return 0
            v=min(V);V=V-{v}
            return max([mt(V)]+[1+mt(V-{u})for u in V if edge(u,v) in F])
        assert n-mt(frozenset(range(n)))==9
    elif n==34:
        v=d['apex'];U=set(range(11));h=d['steps'][0]['prior_hinge']
        # Removing the universal apex gives K5 joined to a five-cycle, rank 8.
        M=join_cycle([6,7,8,9,10],list(range(6)))
        assert v in range(6)
        for t in d['steps']:
            x,y=t['split'];W=set(t['block']);R={tuple(z)for p in t['block_pages'] for z in p}
            assert x==h and y in W-U and W&U=={v,x} and v in W
            if t['cap']:
                c=t['cap'];l={int(a):b for a,b in c['label_map'].items()}
                assert len(W)==11 and set(l.values())==W and l[c['apex']]==v
                assert set(c['ends'])<=set(c['hub']) and {l[j]for j in c['ends']}=={x,y}
                D=join_cycle(c['rim'],c['hub'])-{edge(*c['ends'])}
                assert len(c['hub'])==6 and len(c['rim'])==5
                assert R=={edge(l[a],l[b])for a,b in D}
                # Without v, the private body is K3 joined to C5: rank 6.
            else:
                assert len(W)==9 and R==K(W)-{edge(x,y)}
                # Without v, the private body is K6 else no missing edge.
            # In any seven-word after dropping v, the wing forces x=y;
            # identifying their mixture of old incidences gives the old rank-8 body.
            assert x in U and y not in U
            A=[set(map(tuple,Q))for Q in t['block_pages']]
            assert not A[0]&A[1]
            h=t['new_hinge']
            # Rebuild the prior edge set using actual ownership, supplied below.
            U|=W
        assert U==set(range(n)) and all(edge(v,u) in E for u in U-{v})
        Q=[set(map(tuple,q))for q in d['proof_seed_pages']]
        assert set.union(*Q)==M and not Q[0]&Q[1]
        for t in d['steps']:
            x,y=t['split'];Z=[set(map(tuple,q))for q in t['block_pages']]
            Q=[Q[0]|Z[0],{edge(y if a==x else a,y if b==x else b)for a,b in Q[1]}|Z[1]]
            assert not Q[0]&Q[1]
        assert Q==[set(map(tuple,q))for q in d['pages']]
    elif n in (15,21):
        p=d if n==15 else d['source']
        q=p['split'];X=range(7);S=set(range(7,7+q));T=set(range(7+q,13));A={13,14}
        H=(K(X)-{(0,1)})|K(S|T)|{edge(0,u)for u in S}|{edge(1,u)for u in T}
        assert len(H)==41 and S and T
        F=H|K(A)|{edge(a,v)for a,v in product(A,range(13))}
        assert F==chart(p)
        # Any six-word must give the deleted ends the same colour,
        # then the new 6-clique has only five.
        if n==21:
            u,v=d['port'];e=edge(u,v);N=set(range(15,21));Y=set(d['split_sites'])
            assert e in H and Y and N-Y and e==tuple(d['dropped'])
            F=(F-{e})|K(N)|{edge(u,z)for z in Y}|{edge(v,z)for z in N-Y}|{edge(a,z)for a,z in product(A,N)}
        assert F==E
    else:raise ValueError(n)
    return E

def generative(d):
    src=d['source'];old=src['old'];n0=old['n'];n=src['n'];p,q=src['slot']
    assert q==n0 and src['split']==p
    oldE=old_rank9(old)
    Q=edges(old['pages'][0],n)|{edge(q if a==p else a,q if b==p else b)
                                 for a,b in old['pages'][1]}
    assert Q==edges(src['left'],n) and len(Q)==len(oldE)
    assert set(src['left_private'])==set(range(n0))-{p}
    R=set(range(n0+1,n));assert set(src['right_private'])==R
    W=edges(src['right'],n);H={e for e in W if set(e)<=R}
    A={a for a in R if all(edge(a,b) in H for b in R-{a})};Z=R-A
    assert W==H|{edge(a,b)for a,b in product({p,q},R)}
    if src['wing']=='Sulanke':
        assert len(A)==4 and len(Z)==5 and all(sum(edge(a,b) in H for b in Z-{a})==2 for a in Z)
    elif src['wing']=='K7':
        assert len(A)==7 and not Z
    else:
        assert len(A)==3 and len(Z)==7 and all(K(t)&H for t in combinations(Z,3))
    E=chart(d);M=d['actual_map']
    assert len(M)==n and set(M)==set(range(d['n']))
    L={M[t]for t in src['left_private']+[p,q]};R={M[t]for t in src['right_private']+[p,q]}
    assert len(L)==len(src['left_private'])+2 and len(R)==len(src['right_private'])+2
    assert sorted(L&R)==d['shared'] and len(L&R)>=3
    assert E=={edge(M[a],M[b])for a,b in Q|W}
    return d['n'],len(E),len(L&R)

if __name__=='__main__':
    import json,sys
    from pathlib import Path
    for d in json.loads((Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('certificates.json')).read_text()):
        print('verified vertex-split assembly',*generative(d))
