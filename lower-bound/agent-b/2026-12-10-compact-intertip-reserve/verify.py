"""Independent replay of protected cap swaps, full marker profiles and slack screens."""
import json
from pathlib import Path
from itertools import combinations
from collections import Counter
from rotation_replay import verify_pages,edge
from replay_compact_independent import receiver
from compact_matching_preclusion import inspect

def proper(w,E,n):
    assert len(w)==n and set(w)==set(range(9))
    assert all(w[a]!=w[b]for a,b in E)

def verify_variant(d,p):
    E=verify_pages(d);E0=verify_pages(p);n=d['n'];m=d['marker_n']
    assert n==p['n'] and n-m==9
    r=tuple(d['reserve']);s=tuple(d['spoke_dropped'])
    assert r in E and r not in E0 and s in E0 and s not in E
    assert (E0-{s})|{r}==E
    assert {e for e in E if e[0]>=m}==set(combinations(range(m,n),2))-{s}
    assert len(set(r)&set(s))==1
    proper(d['word9'],E,n);proper(d['rank9_before'],E-{r},n)
    assert d['rank9_before'][r[0]]==d['rank9_before'][r[1]]
    _,A=inspect(d);C=Counter((x>0)+2*(y>0)+4*(z>0)for w,x,y,z in A)
    expected={1:{6:25,7:61},2:{6:15,7:54}}
    assert dict(C)==expected[d['i']]
    slack=6*n-12-len(E);damage=max(y for w,x,y,z in A)
    assert damage=={1:3,2:6}[d['i']]
    print('actual cap swap',n,len(E),'reserve',r,'channels',sorted(C.items()),'contact lower bound',damage,'slack',slack)

def verify_screen(d,p):
    E=verify_pages(p);n=p['n'];m=d['marker_n'];w=d['word'];R=d['core'];T=d['tips']
    assert d['n']==n and sorted(R+T)==list(range(m,n)) and len(R)==7
    assert len(T) in (1,2)
    assert all(edge(a,b)in E for a,b in combinations(R,2))
    assert all(edge(u,v)in E for u in R for v in T)
    assert all(edge(a,b)not in E for a,b in combinations(T,2))
    assert all(w[a]!=w[b]for a,b in E if b<m)
    F=lambda u:{w[v]for v in range(m)if edge(v,u)in E}
    L=[F(u)for u in R];B=[F(u)for u in T]
    allowed=set()
    for a,b in combinations(range(9),2):
        C={a,b}
        if any(C<=q for q in B):continue
        if receiver([set(range(9))-C-q for q in L]):allowed.add((a,b))
    assert allowed==set(map(tuple,d['pairs']))
    D=sorted({a for e in allowed for a in e});slack=6*n-12-len(E)
    assert D==d['hues']==list(range(9)) and slack==d['slack']<len(D)+1

def main():
    D=json.loads(Path(__file__).with_name('certificate.json').read_text())
    for d in D['relocations']:verify_variant(d,D['parents'][f"shared-twin-{d['i']}"])
    for d in D['slack_witnesses']:verify_screen(d,D['parents'][f"{d['source_kind']}-{d['source_index']}"])
    print('verified full-twin budget obstructions:',len(D['slack_witnesses']))

if __name__=='__main__':
    main()
