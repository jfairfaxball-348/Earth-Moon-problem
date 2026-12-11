#!/usr/bin/env python3
"""Replay actual cloned guard paths, three shared-body flags, and positive rows."""
import itertools as I,json
from collections import Counter
from pathlib import Path
from rotation_replay import edge,verify_pages

def K(S):return set(I.combinations(sorted(S),2))
def wcheck(w,n,E,k=9):
    assert len(w)==n and all(type(c)is int and 0<=c<k for c in w)
    assert all(w[u]!=w[v]for u,v in E)
def verify_old(E):
    U=set(range(11));H={e for e in E if set(e)<=U}
    C={e for e in H if e[0]>=6};assert len(C)==5
    assert Counter(u for e in C for u in e)=={u:2 for u in range(6,11)}
    assert H==K(range(6))|{(a,b)for a in range(6)for b in range(6,11)}|C
    return H
def verify_clones(q,d):
    E=verify_pages(q);F=verify_pages(d);H=verify_old(E);assert q['n']==13 and len(E)==60
    x,a,b,k=q['outlet'],q['detector'],q['guard'],q['active'];assert x in range(6)
    S,T,U=map(set,q['support']);assert len(S)==6 and len(T)==len(U)==2
    assert S|T|U==set(range(11))-{x} and len(S)+len(T)+len(U)==10
    P=[set(map(tuple,p))for p in q['pages']]
    assert E==H|{(u,a)for u in S}|{(u,b)for u in T|U}
    assert {(u,a)for u in S}|{(u,b)for u in T}<=P[k]
    assert {(u,b)for u in U}<=P[1-k] and all(a not in e for e in P[1-k])
    assert d['guards']==[b,13,14,15] and d['outlet']==x and d['detector']==a
    B=[set(map(tuple,q))for q in d['pages']]
    assert B[k]==P[k]|{(u,v)for u,v in I.product(T,d['guards'][1:])}
    assert B[1-k]==P[1-k]|{(u,v)for u,v in I.product(U,d['guards'][1:])}
    assert set(map(int,d['word_table']))==set(range(16))
    for j,w in d['word_table'].items():
        wcheck(w,16,F);m=int(j)
        assert m==sum(1<<i for i,t in enumerate(d['guards'])if w[t]==w[a])
        if m:assert w[a]==w[x]
    # An arbitrary number of <=2-neighbour guards can be drawn in
    # parallel on each plane; the union of each guard with a covers old
    # body H except x, forcing the colour of any matching pair to x.
    print('13/60 copy, 16/72 four clone guards, all 16 modes and actual sheets')
def verify_three(d):
    E=verify_pages(d);H=verify_old(E);assert d['n']==17 and len(E)==83
    x=d['outlet'];det=d['detectors'];k=d['passive'];assert x in range(6)
    P=[{tuple(e)for e in z}for z in d['pages']];expected=H|K(det)
    for i,(a,b) in enumerate(d['flags']):
        S,T,U=map(set,d['coverings'][i])
        assert a==det[i]and S|T|U==set(range(11))-{x}
        assert len(S)+len(T)+len(U)==10
        expected|={(u,a)for u in S}|{(u,b)for u in T|U}
        assert not any(a in e and e not in K(det)for e in P[k])
    assert E==expected
    assert set(map(int,d['truth']))=={0,1,2,4}
    for m,w in d['truth'].items():
        wcheck(w,17,E);assert int(m)==sum(1<<i for i,(a,b)in enumerate(d['flags'])if w[a]==w[b])
    source=d['source']['coloring'];w=source+[source[x]]*6
    wcheck(w,17,E-K(det))
    print('17/83 exact nine, at most one of three independent flags on a shared body')
def copy_words(n,E):
    adj={u:set()for u in range(n)}
    for u,v in E:adj[u].add(v);adj[v].add(u)
    W=[-1]*n
    def go(U,k):
        if not U:yield list(W);return
        H={u:{W[v]for v in adj[u]if W[v]>=0}for u in U}
        u=max(U,key=lambda v:(len(H[v]),len(adj[v]&U),len(adj[v]),-v))
        for c in range(min(9,k+1)):
            if c in H[u]:continue
            W[u]=c;yield from go(U-{u},max(k,c+1))
        W[u]=-1
    return go(set(range(n)),0)
def verify_pos(D):
    E=verify_pages(D);G=set(D['groups']);S=[tuple(e)for e in D['flags']]
    assert len(set(S))==len(S) and not set(S)&E and K(G)<=E
    assert {u for u,v in S}==G
    count=0
    for w in copy_words(D['n'],E):
        assert len({u for u,v in S if w[u]==w[v]})>=2;count+=1
    assert count
    print('positive',D['n'],len(E),'forces at least two rows',len(G),'across',count,'canonical words')
def main():
    d=json.loads(Path(__file__).with_name('certificate.json').read_text())
    verify_clones(d['row'],d['multi']);verify_three(d['three_pairs'])
    for p in d['positive']:verify_pos(p)
if __name__=='__main__':main()
