#!/usr/bin/env python3
"""Replay ordinary colour modes and orientable rotation systems; standard library only."""
import itertools as it
import json
from pathlib import Path

def edge(a,b):
    assert a != b
    return tuple(sorted((a,b)))

def verify_pages(record):
    n=record['n']
    pages=[]
    for raw,rot in zip(record['pages'],record['rot'],strict=True):
        assert len(rot)==n
        Q={edge(*f) for f in raw}
        assert len(Q)==len(raw) and all(0<=a<b<n for a,b in Q)
        assert all(len(set(N))==len(N) and set(N)=={b if a==u else a for a,b in Q if u in (a,b)}
                   for u,N in enumerate(rot))
        left=set(range(n))
        while left:
            start=min(left)
            grow=[start]
            C={start}
            for u in grow:
                for w in rot[u]:
                    if w not in C:
                        C.add(w);grow.append(w)
            left-=C
            if len(C)==1:continue
            D={(u,v) for u in C for v in rot[u]}
            todo=D.copy();f=0
            while todo:
                a,b=first=min(todo)
                f+=1
                while (a,b) in todo:
                    todo.remove((a,b));a,b=b,rot[b][(rot[b].index(a)-1)%len(rot[b])]
                assert (a,b)==first
            assert len(C)-len(D)//2+f==2
        pages.append(Q)
    assert len(pages)==2 and not pages[0]&pages[1]
    return pages[0]|pages[1]

def p2(V):return set(it.combinations(sorted(V),2))
def w9(w,E,n):
    assert len(w)==n and all(0<=c<9 for c in w) and all(w[a]!=w[b]for a,b in E)
    assert w[12]==w[6] and w[13]==w[5]
K={1,2,3,5,6,7,8,11}
G={14,15,16,17,18}
C={3,5,6,7}|G
rep={3:3,5:5,6:6,7:7,12:6,13:5,**{j:j for j in G}}
def receiver(x):
    E=verify_pages(x)
    h=x['source'];Q=verify_pages(h)
    assert x['n']==21 and h['n']==20 and p2(K)<=Q and p2(G)<=Q
    for a,b in ((12,6),(13,5)):
        assert {edge(a,c)for c in K-{b}}<=Q
    for u in G:
        assert {(3,u),(7,u)}<=Q
        assert any((v,u)in Q for v in [6,12]) and any((v,u)in Q for v in [5,13])
    n0=sorted(a for a,b in Q if b==19)
    assert len(n0)==7 and {rep[a]for a in n0}==C-{14,16}
    n1=x['contacts']; assert len(n1)==8 and 19 in n1
    assert {rep[a]for a in n1 if a!=19}==C-set(x['palette'])
    assert E==Q|{(u,20)for u in n1}
    T=sorted({(u,v)for u in (14,16)for v in x['palette']if u!=v})
    got=set()
    for a,b,w in x['projections']:
        w9(w,E,21);assert w[19]==w[a] and w[20]==w[b]
        got.add((a,b))
    assert sorted(got)==T
    return E
def check_hall(g):
    F=verify_pages(g);assert g['n']==13
    pairs=list(map(tuple,g['marked_pairs']))
    assert pairs==[(0,3),(1,4),(2,5)]
    q={j:(j-3 if 3<=j<=5 else j)for j in range(13)}
    H={edge(q[u],q[v])for u,v in F}
    assert len(set(q.values()))==10 and H==p2(set(q.values()))
    return F,pairs
def modes(clean=False):
    return {t for t in it.product([0,1],repeat=6)
             if (t[0]or t[1]) and not all((t[0],t[2],t[3]))
             and not all((t[1],t[4],t[5])) and (not clean or not t[2])}
def main():
    p=json.loads(Path(__file__).with_name('certificate.json').read_text())
    for a in p['receivers']:
        receiver(a)
    d=p['dual'];H=verify_pages(d);base=receiver(p['receivers'][p['selected']]);F,T=check_hall(p['gate'])
    R=[{int(a):b for a,b in g.items()}for g in d['roles']]
    B=[[edge(g[u],g[v])for u,v in T]for g in R]
    Q=[B[0][0],B[1][0],*B[0][1:],*B[1][1:]]
    assert [q[0]for q in B]==[(14,19),(7,20)]
    assert set(R[0].values()).isdisjoint(R[1].values())
    assert H==base|set.union(*({edge(g[u],g[v])for u,v in F}for g in R))
    for q in p['charts']:
        n=q['n'];E=verify_pages(q);want=modes(q['fold_kind']=='physical rail')
        if q['fold_kind']=='unfolded':
            m={u:u for u in range(43)}
        else:
            I=dict(q['ident']);keep=sorted(set(range(43))-set(I));m0={u:j for j,u in enumerate(keep)}
            m={u:m0[I.get(u,u)]for u in range(43)}
        assert E=={edge(m[u],m[v])for u,v in H}
        M=[edge(m[u],m[v])for u,v in Q]
        assert M==list(map(tuple,q['pairs']))
        if q['fold_kind']=='physical rail':assert M[2] in E
        if q['fold_kind']=='shared private':
            A={u for u in q['ident'][0]+q['ident'][1]}
            assert len(A)==4 and all(u>=21 for u in A)
        words=set()
        for t,w in q['mode_words']:
            w9(w,E,n)
            assert tuple(int(w[u]==w[v])for u,v in M)==tuple(t)
            words.add(tuple(t))
        assert words==want
        print('native mixed Hall fork',n,len(E),[len(x)for x in q['pages']],len(words),q['fold_kind'])
if __name__=='__main__':main()
