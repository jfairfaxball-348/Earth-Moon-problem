#!/usr/bin/env python3
import json
from itertools import combinations
from pathlib import Path
from rotation_replay import edge, verify_pages

def clique(Q):
    return {edge(a,b) for a,b in combinations(Q,2)}

def word(w,E,k,n):
    assert len(w)==n and set(w)==set(range(k))
    assert all(w[u]!=w[v] for u,v in E)

def check():
    d=json.loads(Path(__file__).with_name('graphs.json').read_text())
    A=d['source']
    B,=d['charts']
    body=clique(range(3,9))
    for x,y,z in [(3,4,9),(9,11,14)]:
        body.remove(edge(x,y))
        body|=clique([x,*range(z,z+5)])-{edge(x,z)}
        body.add(edge(y,z))
    assert body=={edge(*q) for q in A['body']}
    K=clique(range(3))|body|{(u,v) for u in range(3) for v in range(3,19)}
    P=verify_pages(A)
    assert len(K)==94 and P[0]|P[1]==K
    word(A['word9'],K,9,19)
    W=verify_pages(B)
    E={edge(*q) for q in B['edges']}
    assert B['old']==19 and B['n']==20 and len(E)==103 and W[0]|W[1]==E
    X={(0,3),(2,13)}
    assert P[0]-W[0]==X and P[1]<=W[1] and X<=W[1]
    assert ({q for q in E if max(q)<19})==K and tuple(map(len,W))==(50,53)
    L=set(B['reader_contacts'])
    assert E-K=={(u,19) for u in L} and len(L)==9
    held=tuple(B['held'])
    assert held==(13,19) and held in W[0]
    w=B['word9_blank']
    word(w,E-{held},9,20)
    assert w[13]==w[19] and {w[u] for u in L}==set(range(9))
    word(B['word9'],E,9,20)
    sets=[L]
    for C in d['second']:
        assert C['n']==21 and C['old']==20 and C['first_held']==list(held)
        Q=verify_pages(C)
        F=Q[0]|Q[1]
        assert F=={edge(*q) for q in C['edges']} and len(F)==112 and tuple(map(len,Q))==(55,57)
        assert {q for q in F if max(q)<20}==E
        U=set(C['reader_contacts'])
        assert F-E=={(u,20) for u in U} and len(U)==9 and 19 not in U
        fk=tuple(C['held'])
        assert fk==(0,20)
        y=C['word9_blank']
        word(y,F-{fk},9,21)
        assert y[0]==y[20] and {y[u] for u in U}==set(range(9))
        word(C['word9'],F,9,21)
        sets.append(U)
        print('21/112: 55+57 spherical, entire first reader retained, new held spoke vetoes a mode surviving it')

    C,=d['released']
    assert C['n']==21 and C['old']==19 and C['released']==1
    Q=verify_pages(C)
    F=Q[0]|Q[1]
    assert F=={edge(*q) for q in C['edges']} and len(F)==111 and tuple(map(len,Q))==(55,56)
    U0,U1=map(set,C['body_sets'])
    assert len(U0)==len(U1)==6 and (U0|U1)<=set(range(3,19))
    assert F==K|{(r,19) for r in U0|{0,2}}|{(r,20) for r in U1|{0,2}}|{(19,20)}
    assert C['held']==[19,20]
    y=C['word9_blank']
    word(y,F-{(19,20)},9,21)
    assert y[19]==y[20]==y[1] and len({y[u] for u in U0})==len({y[u] for u in U1})==6
    word(C['word9'],F,9,21)
    print('21/111: 55+56 spherical, same anchor absent on both readers, real held comparison')

    neighbours=[set() for _ in range(19)]
    for u,v in body:
        neighbours[u].add(v)
        neighbours[v].add(u)
    order=sorted(range(3,19),key=lambda u:(-len(neighbours[u]),u))
    prior=[[v for v in neighbours[u] if v in order[:i]] for i,u in enumerate(order)]
    counts=[0]*8
    released=[0,0]
    colors=[0,1,2]+[-1]*16
    def enumerate_words(i,k):
        if i==16:
            assert k==9
            mask=sum(1<<j for j,S in enumerate(sets) if len({colors[u] for u in S})==9)
            counts[mask]+=1
            if len({colors[u] for u in U0})==len({colors[u] for u in U1})==6:
                released[0]+=1
                if not mask&1:
                    released[1]+=1
            return
        u=order[i]
        exclude={colors[v] for v in prior[i]}
        for c in range(3,min(k+1,9)):
            if c not in exclude:
                colors[u]=c
                enumerate_words(i+1,max(k,c+1))
        colors[u]=-1
    enumerate_words(0,3)
    assert counts==d['counts']==[78628,9524,4772,244,4160,856,280,32]
    print('released pair vetoes',released[0],'old modes, including',released[1],'unblocked by the first independent reader')
    print('98,496 normalized old partitions; first eliminates 10,656, then two alternatives eliminate 5,052 or 4,440 further')
    print('20/103: 50+53 spherical, all 94 old edges retained, exact nine, held 13–19 vetoes the saved old mode')

if __name__=='__main__':
    check()
