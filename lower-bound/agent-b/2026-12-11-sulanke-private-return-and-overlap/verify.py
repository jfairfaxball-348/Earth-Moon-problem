#!/usr/bin/env python3
"""Replay palette conflict, physical source arms, and the universal return screen."""
import itertools as I,json
from collections import Counter
from pathlib import Path
from rotation_replay import edge,verify_pages

def clique(S):return set(I.combinations(sorted(S),2))
def word(w,n,E,k):
    assert len(w)==n and all(type(c)is int and 0<=c<k for c in w)
    assert all(w[u]!=w[v]for u,v in E)
def K33(n,E):
    F=[set()for _ in range(n)]
    for u,v in E:F[u].add(v);F[v].add(u)
    return any(len(F[u]&F[v]&F[w])>=3 for u,v,w in I.combinations(range(n),3))

def verify_returns(arm,F):
    n=arm['n'];x=arm['x'];a,b=arm['guards'];adj={u:set()for u in range(n)}
    for u,v in F:adj[u].add(v);adj[v].add(u)
    old=sorted(set(range(n))-{a,b,x})
    bits={a:0,b:3};counts=Counter()
    def test():
        counts['valid side maps']+=1
        bucket=[0]*16;sz=[1]*4
        for z in bits.values():sz[z&1]+=1;sz[2+(z>>1)]+=1
        cap=[0 if v==1 else 1 if v==2 else 3*v-6 for v in sz]
        for u,v in F:
            if u==x:u=v
            elif v==x:v=u
            m=0
            for j in (0,1):
                p,q=(bits[u]>>j)&1,(bits[v]>>j)&1
                if p==q:m|=1<<(2*j+p)
            assert m
            bucket[m]+=1
        # Rebuild forced literal sets with original endpoints, never identify x.
        force=[[],[]]
        for u,v in F:
            w,z=(v,v)if u==x else (u,u)if v==x else (u,v)
            m=0
            for j in (0,1):
                p,q=(bits[w]>>j)&1,(bits[z]>>j)&1
                if p==q:m|=1<<(2*j+p)
            if m.bit_count()==1:force[(m.bit_length()-1)//2].append((u,v))
        for S in range(1,16):
            if sum(q for j,q in enumerate(bucket)if j&S==j)>sum(q for j,q in enumerate(cap)if S>>j&1):
                counts['Euler slots']+=1;return
        if any(K33(n,p)for p in force):counts['literal K33']+=1;return
        assert len({bits[u]for u in old})==1 and bits[old[0]] in (1,2)
        counts['opposite isolates']+=1
    def go(i):
        if i==len(old):test();return
        u=old[i]
        for q in sorted({0,1,2,3}-{bits[v]^3 for v in adj[u]if v in bits}):
            bits[u]=q;go(i+1)
        bits.pop(u,None)
    go(0)
    assert counts=={'valid side maps':172,'Euler slots':84,'literal K33':86,'opposite isolates':2}
    # The two survivors are exact oppositely isolated probes. Their vertex
    # identification would preserve both plane drawings (on each page one
    # endpoint is isolated), and produce (K7-e) join C5, 12/60 with a universal
    # vertex, excluded by the published 12-vertex extremal classification.
    print(dict(counts))

def shared_body(q,h,F):
    Z=verify_pages(q);assert q['n']==15 and len(Z)==71
    old=set(range(11));x=q['outlet'];det=q['detectors'];assert x in range(6)
    assert {e for e in Z if set(e)<=old}=={e for e in F if set(e)<=old}
    assert len(det)==2 and set(det)=={11,13} and tuple(sorted(det))in Z
    P=[set(map(tuple,p))for p in q['pages']];k=q['passive']
    G={e for e in Z if set(e)<=old}
    for i,(a,b) in enumerate(q['flags']):
       assert a==det[i] and b==a+1
       A,B,C0=map(set,q['coverings'][i])
       assert len(A|B|C0)==len(A)+len(B)+len(C0)==10 and A|B|C0==old-{x}
       assert {(u,a)for u in A}|{(u,b)for u in B}<=P[1-k]
       assert {(u,b)for u in C0}<=P[k]
       assert all(a not in e for e in P[k] if e!=edge(*det))
       G|={(u,a)for u in A}|{(u,b)for u in B|C0}
    assert G|{edge(*det)}==Z
    assert set(int(m)for m in q['truth'])=={0,1,2}
    for m,w in q['truth'].items():
       word(w,15,Z,9)
       assert sum((1<<i)for i,(u,v)in enumerate(q['flags'])if w[u]==w[v])==int(m)
    before=q['source']['coloring']+[q['source']['coloring'][x]]*4
    word(before,15,Z-{edge(*det)},9)
    assert before[det[0]]==before[det[1]]
    print('15/71 exact nine, shared-body two-flag NAND and a real final edge')

def main():
    D=json.loads(Path(__file__).with_name('certificate.json').read_text())
    h=D['arm'];p=D['host'];t=D['target'];g=D['core']
    F=verify_pages(h);H=verify_pages(p)
    assert h['n']==13 and len(F)==60 and p['n']==12 and len(H)==56
    x=h['x'];a,b=h['guards'];assert {a,b}=={11,12} and x in range(6)
    U=set(range(11))
    # The local source orders 0..5 as the six-clique, 6..10 as the rim.
    cycle={e for e in F if all(u in range(6,11)for u in e)}
    assert len(cycle)==5
    rim={v:{w for w in range(6,11)if w!=v and edge(v,w)in cycle}for v in range(6,11)}
    assert all(len(s)==2 for s in rim.values())
    # On five labels a simple 2-regular graph is C5.
    assert {e for e in F if set(e)<=U}==clique(range(6))|{(u,v)for u in range(6)for v in range(6,11)}|cycle
    S=[u for u,v in F if u in U and v in (a,b)]
    assert sorted(S)==sorted(U-{x}) and edge(a,b)not in F
    verify_returns(h,F)
    A=clique(range(5))|clique(range(5,9))|clique(range(9,12))|{(i,j)for i in range(9)for j in range(9,12)}
    assert H>=A
    flags=[tuple(f)for f in t['selected_flags']];det={int(i):u for i,u in t['detectors'].items()}
    J={tuple(e)for e in t['comparison_edges']};assert len(flags)==6 and len(set(flags))==6
    assert not set(flags)&H and all(edge(det[i],det[j])in H for i,j in J)
    observed=[]
    for W in I.permutations([0,1,2,3,4,8],4):
        c=list(range(5))+list(W)+[5,6,7]
        if any(c[u]==c[v]for u,v in H):continue
        V={i for i,(u,v)in enumerate(flags)if c[u]==c[v]}
        assert any(set(e)<=V for e in J)
        observed.append(V)
    assert observed
    maps=[{int(k):v for k,v in q.items()}for q in t['mounts']]
    y=maps[0][x];M=set(range(12))|{y}
    for i,q in enumerate(maps):
        assert len(set(q.values()))==13 and set(q)==set(range(13))
        assert q[x]==y and q[a]==det[i] and edge(q[a],q[b])==flags[i]
        assert set(q.values())&M=={y,*flags[i]};M.update(q.values())
    E={tuple(e)for e in t['edges']}
    assert E==H|{edge(q[u],q[v])for u,v in F for q in maps}
    word(t['word10'],t['n'],E,10)
    L=g['retained_labels'];R={tuple(e)for e in g['edges']};changed=set(range(t['n']))-set(L)
    assert len(changed)==1
    v=next(iter(changed));assert sum(v in e for e in E)<9 and v in range(12)
    assert all(v not in tuple(q.values())for q in maps)
    assert all(v not in e for e in flags)
    assert {edge(L[a],L[b])for a,b in R}=={e for e in E if v not in e}
    assert len(H)+len(flags)>6*12-12
    assert len({e for e in H if v not in e})+len(flags)>6*11-12
    word(g['word10'],g['n'],R,10)
    shared_body(D['shared_body'],h,F)
    print('73/416 and its 72/409 kernel: exactly ten, excluded from biplanarity by six disjoint return paths')
if __name__=='__main__':main()
