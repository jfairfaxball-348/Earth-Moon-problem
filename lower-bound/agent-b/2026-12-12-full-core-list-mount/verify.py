"""Rank-nine donor, physical reserve, exact lists, and whole surviving nine-core."""
import json
from pathlib import Path
from itertools import combinations
from rotation_replay import verify_pages,edge
D=json.loads(Path(__file__).with_name('graphs.json').read_text())
def k(V):return set(combinations(sorted(V),2))
def fine(W,F,n):
    assert len(W)==n and all(0<=c<9 for c in W) and all(W[u]!=W[v]for u,v in F)
def rank(d):
    F={edge(*e)for e in d['edges']};n=d['n'];K=d['clique'];assert len(K)==8 and k(K)<=F
    fine(d['word'],F,n);A=[set()for _ in range(n)]
    for u,v in F:A[u].add(v);A[v].add(u)
    C=[255]*n
    for j,v in enumerate(K):
        C[v]=0
        for u in A[v]:C[u]&=~(1<<j)
    T=set(range(n))-set(K)
    def rec():
        if not T:return True
        v=min(T,key=lambda u:(C[u].bit_count(),-len(A[u]),u));w=C[v]
        if not w:return False
        T.remove(v)
        while w:
            b=w&-w;w^=b;changed=[]
            for u in A[v]&T:
                if C[u]&b:changed.append(u);C[u]^=b
            if rec():return True
            for u in changed:C[u]^=b
        T.add(v);return False
    assert not rec();return F
R=rank(D['ranknine'])
def inspect(d):
    A=verify_pages(d);F=A[0]|A[1];n=d['n'];r=tuple(d['held'])
    assert r==(107,108) and r in A[d['held_page']] and R<=F
    fine(d['word9'],F,n);fine(d['before'],F-{r},n)
    assert d['before'][r[0]]==d['before'][r[1]]
    assert min(sum(u in e for e in F)for u in range(n))>=9
    return F,r
def lists(F,V,w):
    return {u:set(range(9))-{w[v]for v in range(107)if edge(u,v)in F}for u in V}
for d in D['charts']:
    base=d['donor_graph'];B={edge(*e)for Q in base['pages']for e in Q};fine(base['word9'],B,107)
    p=d['pair'];F,r=inspect(p);assert F&k(range(107))==B and len(B)==590 and len(F)==607
    W=p['before'][:107];fine(W,B,107)
    P=lists(F,r,W);c,=P[r[0]];assert P[r[1]]=={c}
    t=d['extended'];G,r0=inspect(t);assert r==r0 and p['held_page']==t['held_page']
    assert t['before'][:107]==W and G&k(range(107))==B
    L=lists(G,range(107,t['n']),W)
    add=G&k(range(107,t['n']))
    if t['variant']=='triangle':
        assert add==k(range(107,110)) and len(G)==614 and t['n']==110
        assert len(L[107])==2 and L[107]==L[108]==L[109]
        cut=set(map(tuple,t['deleted']))
    else:
        assert len(add)==4 and t['n']==111 and len(G)==622
        z=next(u for u in r if edge(u,109)in add);zz=next(u for u in r if u!=z)
        assert add==k([z,109,110])|{r}
        P=L[109];assert len(P)==2 and L[110]==P and L[z]==P|{c} and L[zz]=={c}
        cut=set(map(tuple,t['removed']))
    assert G&k(range(109))==F-cut
    assert all(sum(u in e for e in G)==9 for u in range(107,t['n']))
    print(t['n'],len(G),t['variant'],'verified: full nine-core, old word blocked with the same real reserve, still exactly nine')
for d in D['parallel']:
    parent=D['charts'][d['index']]['extended'];J,r=inspect(parent);F,r0=inspect(d)
    assert r==r0 and parent['held_page']==d['held_page']
    assert d['n']==112 and len(F)==631 and F&k(range(110))==J and parent['variant']=='triangle'
    x,y=tuple(d['local_closing']);assert (x,y)==(110,111) and (x,y)in {tuple(e)for e in d['pages'][d['local_owner']]}
    R0=[{u for u in range(107)if edge(u,v)in F}for v in (x,y)]
    assert all(len(Q)==8 for Q in R0) and R0==[set(Q)for Q in d['rosters']]
    assert {e for e in F-J if e!=(x,y)}=={edge(u,v)for v,Q in zip((x,y),R0,strict=True)for u in Q}
    before_other=d['new_before'];fine(before_other,F-{(x,y)},112)
    L=lists(F,(x,y),before_other)
    assert L[x]==L[y] and len(L[x])==1
    # This old word already extends the entire first triangle, with its
    # actual bridge present; the pair is a genuinely different filter.
    fine(before_other[:110],J,110)
    B=parent['before'];xp=lists(F,(x,y),B)
    assert xp[x] and xp[y] and len(xp[x]|xp[y])>=2
    # Conversely this branch would pass the pair regardless of the first
    # triangle; the first triangle directly rejects it by the above replay.
    print('112/631: two genuinely different local filters, both native simultaneously, min degree nine')
