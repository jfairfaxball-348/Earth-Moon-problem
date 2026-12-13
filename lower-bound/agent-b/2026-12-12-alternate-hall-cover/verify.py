from pathlib import Path
from itertools import combinations
import json
from rotation_replay import edge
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
def norm(w):
    P={}
    return tuple(P.setdefault(c,len(P))for c in w)
D=json.loads(Path(__file__).with_name('candidates.json').read_text())
for a in D:
    m=a['old_n'];n=a['n'];F={tuple(e)for e in a['edges']};S={tuple(e)for e in a['old_edges']}
    assert len(F) in (137,138) and n==25 and len(S)==50 and m==11 and not has_K9(n,F)
    assert sorted({q for q in F if q[1]<m})==sorted(S)
    L=[set(c)for c in a['receiver_cliques']];assert len(L)==2 and len(L[0])==len(L[1])==7 and not L[0]&L[1]
    for Q in L:assert set(combinations(sorted(Q),2))<=F
    N={v:{u for u in range(m)if edge(u,v)in F}for v in range(m,n)}
    w=a['word10']
    assert len(w)==n and min(w)>=0 and max(w)<10 and all(w[u]!=w[v]for u,v in F)
    cert=set(map(tuple,a['old_word_table']));T=set()
    for w in normalized_words(m,S,a['old_clique']):
        R=norm(w);T.add(R)
        assert any(len(set.intersection(*[{R[u]for u in N[v]}for v in Q]))>=3 for Q in L)
    assert T==cert and len(T)==5
    assert min(sum(u in e for e in F)for u in range(n))>=9
    print('exact ten, K9-free, full nine-core:',n,len(F),'two-layer split not certified')
