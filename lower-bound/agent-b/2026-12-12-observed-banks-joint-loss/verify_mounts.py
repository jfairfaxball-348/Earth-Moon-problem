"""Check actual native Hall mounts, with both complete planar rotations."""
from pathlib import Path
from itertools import combinations
import json
from rotation_replay import verify_pages,edge
D=json.loads(Path(__file__).with_name('mounts.json').read_text())
A=D['compact'];C={tuple(e)for Q in A['pages']for e in Q if e[1]>=9}
F0={tuple(e)for Q in D['old_pages']for e in Q}
K7=set(range(107,114));K6=set(range(114,120));ports=D['k7_ports'];oldroot=tuple(D['k7_held'])
def norm(w):
    R={}
    return tuple(R.setdefault(c,len(R))for c in w)
def proper(w,F):
    assert len(w)==120 and min(w)>=0 and max(w)<9 and all(w[u]!=w[v]for u,v in F)
def geo(d,m):
    X=verify_pages(d);F=X[0]|X[1];assert d['n']==120 and len(F)==m
    assert min(sum(u in e for e in F)for u in range(120))>=9
    rho={int(u):v for u,v in d['map'].items()};assert len(set(rho.values()))==15
    E=tuple(d['held']);assert E in X[d['held_page']]
    cuts={tuple(e)for Q in d['cuts']for e in Q};assert cuts<=F0 and all(v<107 for u,v in cuts)
    assert {q for q in F if q[1]<114}==F0-cuts
    assert {q for q in F if q[1]in K6}=={edge(rho[u],rho[v])for u,v in C}
    assert oldroot in F and set(combinations(sorted(K7),2))<=F
    for v in K7:
        assert {j%3 for j,u in enumerate(ports)if edge(u,v)in F}=={0,1,2}
    h=[rho[u]for u in range(8)]
    assert edge(h[0],h[1])in F and edge(h[2],h[3])in F
    proper(d['word9'],F)
    proper(d['before'],F-{E});assert d['before'][E[0]]==d['before'][E[1]]
    assert norm([d['before'][u]for u in h])==(0,1,0,1,2,2,3,3)
    return F,E,h
d=D['independent'];F,E,h=geo(d,662);assert max(h)<107
for tag,removed,p,q in [('before_old',{oldroot},True,False),('before_new',{E},False,True),('before_both',{oldroot,E},True,True)]:
    w=d[tag];proper(w,F-removed)
    for u,v in removed:assert w[u]==w[v]
    assert (norm([w[u]for u in ports])==(0,1,2,0,1,2))==p
    assert (norm([w[u]for u in h])==(0,1,0,1,2,2,3,3))==q
print('native 120/662: two independent conditional losses; both before-modes also extend jointly')
d=D['coupled'];F,E,h=geo(d,660)
assert sorted(set(h)&K7)==[108,113] and h[1]==108 and h[5]==113
print('native 120/660: shares actual K7 interior labels 108 and 113 with the K6 aperture; both planar sheets and global nine-word checked')
def match(L):
    if not L:return True
    X=min(L,key=len);R=L.copy();R.remove(X)
    return any(match([Q-{c}for Q in R])for c in X)
d=D['joint'];P=verify_pages(d);F=P[0]|P[1];assert d['n']==120 and len(F)==660
assert min(sum(u in q for q in F)for u in range(120))>=9
proper(d['word9'],F)
held=tuple(d['held']);assert held in P[d['held_page']]
proper(d['before'],F-{held});assert d['before'][held[0]]==d['before'][held[1]]
w=d['coupled_old_word'];m=107;s=d['shared'];assert len(s)==1 and s==[108]
s=s[0];assert len(w)==m and all(w[u]!=w[v]for u,v in F if v<m)
ports0={u for u,v in F if u<m<=v};a=dict(d['pin_template'])
assert set(a)==ports0 and len(a)==16 and all(a[u]==w[u]for u in a)
assert not any(u in K7-{s} and v in K6 for u,v in F)
assert set(combinations(sorted(K7),2))<=F and set(combinations(sorted(K6),2))<=F
available=lambda v:set(range(9))-{w[u]for u in ports0 if edge(u,v)in F}
L7=[];L6=[]
for c in sorted(available(s)):
    if match([available(v)-{c}for v in sorted(K7-{s})]):L7.append(c)
    if match([available(v)-({c}if edge(s,v)in F else set())for v in sorted(K6)]):L6.append(c)
assert L7 and L6 and not set(L7)&set(L6)
assert L7==[1]
print('native 120/660 with 16 pinned old sites: shared site 108 has',L7,'in the K7 and',L6,'in the K6; genuine joint loss')
