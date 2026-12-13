"""Native asymmetric Ore chain and exact-ten adjacent-site proxy lift."""
import argparse
from itertools import combinations
from pathlib import Path
import json
from rotation_replay import edge,verify_pages

def edges(raw):
    return {edge(*e) for e in raw}

def compact(F,n):
    if n==9:
        assert F==set(combinations(range(9),2))
        return
    assert n==11
    Q=set(combinations(range(11),2))-F
    V={x for e in Q for x in e}
    assert len(Q)==len(V)==5 and all(sum(v in e for e in Q)==2 for v in V)
    # K6 joined to a five-cycle, which requires nine colours.

def source():
    D=json.loads(Path(__file__).with_name('donor.json').read_text())
    ref=D['source'];P=ref['base_pages'];F=edges(P[0])|edges(P[1]);compact(F,11)
    V=set(range(11))
    for t in ref['steps']:
        L=t['local_pages'];E=edges(L[0])|edges(L[1])
        g=edge(*t['local_gap']);p=edge(*t['old_edge']);M=dict(t['new_map'])
        assert p in F and g not in E and len(M)==len(set(M.values()))==t['local_order']
        compact(E|{g},t['local_order'])
        c,=set(M.values())&V
        x,=set(p)-{c}; y,={M[v] for v in g}-{c}
        assert edge(x,y)==tuple(t['bridge'])
        F=(F-{p})|{edge(M[u],M[v])for u,v in E}|{edge(x,y)}
        V|=set(M.values())
    # Each actual Hajós join preserves the lack of an eight-colouring:
    # both deleted edges' endpoints must agree, contradicting the bridge.
    # The first compact wing is an actual (K6 minus one edge) join C5.
    C={0,2,5,6,7,8};R=[1,4,3,9,10]
    J=set(combinations(sorted(C),2))-{(0,2)}
    J|={edge(u,v)for u in C for v in R}
    J|={edge(R[i],R[(i+1)%5])for i in range(5)}
    assert F&set(combinations(range(11),2))==J and len(J)==49
    P=verify_pages(D['layout'])
    w=ref['colouring9']
    assert P[0]|P[1]==F and len(w)==29 and len(set(w))==9
    assert all(w[u]!=w[v]for u,v in F)
    assert (2,11)in P[0] and not any(11 in e for e in P[1])
    assert {v for a,b in P[0] for v in (a,b) if 0 in (a,b) and v!=0}=={18}
    return P,w

def chain(joins):
    B,w0=source()
    w=w0.copy(); P=[R.copy()for R in B]
    a,b=11,2
    final=[]
    for _ in range(joins):
        q=len(w)
        new={v:q+v-1 for v in range(1,29)}
        M=[new|{0:a},new|{0:b}]
        assert edge(a,b)in P[0]|P[1] and not any(a in e for e in P[1])
        P=[(P[h]-{edge(a,b)})|{edge(M[h][u],M[h][v])for u,v in B[h]} for h in (0,1)]
        assert not P[0]&P[1]
        # This is a vertex sum on each page; the two pages need not use
        # the same attachment site. An eight-word would agree at a,b
        # and so lift back to an eight-word on the right donor.
        ren={i:i for i in range(9)}
        ren[w0[0]],ren[w[b]]=w[b],w0[0]
        w += [ren[w0[v]]for v in range(1,29)]
        s=new[18]
        if w[s]==w[a]:
            N={v for S in P for e in S if s in e for v in e if s!=v}
            c=min(set(range(9))-{w[v]for v in N})
            w[s]=c
        assert len(w)==q+28 and all(w[v]!=w[u]for S in P for u,v in S)
        final=[a,s]
        a,b=new[11],new[2]
    n=len(w);F=P[0]|P[1]
    assert n==29+28*joins and len(F)==134+133*joins
    return n,P,w,final

def proxy_lift(n,F,w,groups):
    # Groups are disjoint. Same colour within a group guarantees the
    # exhibited k+1 word, not the lower-bound proof.
    S=set().union(*map(set,groups))
    assert sum(map(len,groups))==len(S)
    assert all(len({w[v]for v in Q})==1 for Q in groups)
    T=F|{(v,n)for v in range(n)if v not in S};c=w+[9]
    for i,Q in enumerate(groups,1):
        N={b if a in Q else a for a,b in F if a in Q or b in Q}
        N|={a for a,b in F if b in Q}
        T|={(n,n+i)}|{(u,n+i)for u in N}
        c.append(w[Q[0]])
    m=n+1+len(groups)
    assert len(c)==m and len(set(c))==10 and all(c[u]!=c[v]for u,v in T)
    # In a hypothetical 9-word let z be the apex hue. Its old hue
    # class is independent and contained in S. Recolour each member
    # from its proper proxy, which sees all its actual old neighbours.
    # No proxy has hue z, so this is an eight-word on the old donor.
    return dict(n=m,edges=sorted(T),word10=c,groups=groups)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--joins',type=int,default=1)
    p.add_argument('--out',type=Path)
    a=p.parse_args();assert a.joins>=1
    n,P,w,active=chain(a.joins)
    assert edge(*active) in P[0] and [sum(v in e for U in P for e in U)for v in active]==[8,8]
    d=proxy_lift(n,P[0]|P[1],w,[[active[0]],[active[1]]])
    if a.joins==1:
        D=json.loads(Path(__file__).with_name('first_lift.json').read_text())
        assert verify_pages(D['ore'])==P and D['ore']['word9']==w
        assert D['cloned']['edges']==[list(x)for x in d['edges']] and D['cloned']['word10']==d['word10']
    print('native rank-nine donor',n,sum(map(len,P)))
    print('exact-ten but blocked by retained compact wing',d['n'],len(d['edges']),'adjacent old proxy sites',active)
    if a.out:a.out.write_text(json.dumps(d)+'\n')
if __name__=='__main__':main()
