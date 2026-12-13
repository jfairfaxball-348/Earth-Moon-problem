"""Independently replay three native shared-port graphs and their nine-colour projections."""
from pathlib import Path
import json
from itertools import combinations
from rotation_replay import edge,verify_pages
D=json.loads(Path(__file__).with_name('certificate.json').read_text())
def get(d):
    P=verify_pages(d);F=P[0]|P[1];e=tuple(d['held']);assert e in P[d['held_page']]
    assert d['before'][e[0]]==d['before'][e[1]]
    w=d['before'];assert len(w)==d['n'] and min(w)>=0 and max(w)<9
    assert all(w[u]!=w[v]for u,v in F-{e})
    if 'word9' in d:
        w=d['word9'];assert len(w)==d['n'] and min(w)>=0 and max(w)<9
        assert all(w[u]!=w[v]for u,v in F)
    return F,e
def partitions(n,w=()):
    if n==0:yield w
    else:
        for c in range(max(w,default=-1)+2):yield from partitions(n-1,w+(c,))
def colour(n,F,k,pinned=()):
    N=[set()for _ in range(n)]
    for u,v in F:N[u].add(v);N[v].add(u)
    if any(v<len(pinned)and pinned[u]==pinned[v]for u,v in F):return False
    A=[(1<<k)-1 for _ in range(n)];free=set(range(len(pinned),n))
    for u,c in enumerate(pinned):
        for v in N[u]&free:A[v]&=~(1<<c)
    def rec():
        if not free:return True
        u=min(free,key=lambda i:(A[i].bit_count(),-len(N[i]),i));z=A[u]
        free.remove(u)
        while z:
            q=z&-z;z^=q;t=[v for v in N[u]&free if A[v]&q]
            for v in t:A[v]^=q
            if rec():return True
            for v in t:A[v]^=q
        free.add(u);return False
    return rec()

def normalized_words(n,F,K):
    W=[-1]*n;U=set(range(n))-set(K)
    assert set(combinations(sorted(K),2))<=F
    for k,u in enumerate(K):W[u]=k
    N={v:{u for u in range(n)if u!=v and edge(u,v)in F}for v in range(n)}
    def go(k):
        if not U:
            yield W[:];return
        u=min(U,key=lambda i:(-len({W[v]for v in N[i]if W[v]>=0}),-len(N[i]),i))
        C={W[v]for v in N[u]};U.remove(u)
        for i in range(min(9,k+1)):
            if i not in C:
                W[u]=i
                yield from go(max(i+1,k))
        W[u]=-1;U.add(u)
    yield from go(len(K))

for b in D['native']:
    F,e=get(b);n=b['n'];assert n==13
    U=set(range(6,13));B=set(b['right_private']);assert 1<=len(B)<=3
    assert set(combinations(sorted(U),2))<=F
    expect={(0,1),(0,5),(1,5),(2,3),(2,4)};assert {q for q in F if q[1]<6}==expect
    for v in U:
        R={u for u in range(6)if edge(u,v)in F}
        assert R==({2,3,4,5}if v in B else {0,1,5})
    AA=[w for w in partitions(6)if all(w[u]!=w[v]for u,v in expect)]
    yes={w for w in AA if colour(13,F,9,w)}
    assert yes=={w for w in AA if not {w[0],w[1]}<={w[2],w[3],w[4]}}
    assert all(colour(13,F-{e},9,w)for w in AA)
    print('native 13/'+str(len(F))+' exact unordered palette containment veto and real held edge')
def has_K9(n,F):
    N=[{v for v in range(n)if u!=v and edge(u,v)in F}for u in range(n)]
    def go(S,k):
        if k==0:return True
        S=sorted(S)
        for i,u in enumerate(S):
            if len(S)-i<k:return False
            if go(set(S[i+1:])&N[u],k-1):return True
        return False
    return go(set(range(n)),9)
for t in D['targets']:
    d=t['old'];m=d['n'];n=t['n'];U=list(range(m,n));F={tuple(q)for q in t['edges']}
    S={tuple(q)for Q in d['pages']for q in Q}
    assert n==m+7 and len(F)<=6*n-12 and {q for q in F if q[1]<m}==S and not has_K9(n,F)
    assert set(combinations(U,2))<=F
    P=[{u for u in range(m)if edge(u,v)in F}for v in U]
    for v,J in zip(U,P,strict=True):
        target=set(t['left']if v<U[t['group']]else t['right'])|{t['guard']}
        target|=set(t['pivot_proxies'])if v==t['relaxed']else {t['pivot']}
        assert J==target and len(J)==4
    w=t['word10'];assert len(w)==n and min(w)>=0 and max(w)<10 and all(w[u]!=w[v]for u,v in F)
    j=0
    for w in normalized_words(m,S,d['clique']):
        j+=1;assert len(set(w))==9
        Q=[{w[u]for u in a}for a in P]
        assert len(set.intersection(*Q))>=3
    assert j==t['old_partition_count']
    N=set(range(n));J=F.copy()
    while True:
        Q={u for u in N if sum(u in e for e in J)>=9}
        if Q==N:break
        N=Q;J={e for e in J if set(e)<=N}
    assert len(N)==18 and len(J)==99 and len(J)>6*len(N)-12
    print('exact 10, K9-free',n,len(F),'old words',j,'excluded by hereditary 18/99 density')
