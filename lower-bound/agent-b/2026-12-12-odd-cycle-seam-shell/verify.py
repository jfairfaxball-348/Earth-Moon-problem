"""Independently verify literal rotations, six-chromatic shell and modal words."""
import json
from pathlib import Path
from itertools import combinations
from rotation_replay import edge, verify_pages

def clique(U):
    return set(combinations(sorted(U),2))
def join(U,V):
    return {edge(a,b)for a in U for b in V}
def cycle(V):
    return {edge(a,b)for a,b in zip(V,V[1:]+V[:1])}
def sulanke(U,F):
    assert len(U)==11
    J={u for u in U if all(edge(u,v)in F for v in U-{u})}
    R=U-J
    assert len(J)==6 and len(R)==5
    assert all(sum(edge(u,v) in F for v in R-{u})==2 for u in R)
def proper(w,F,n):
    assert len(w)==n and set(w)<=set(range(9)) and all(w[u]!=w[v]for u,v in F)
for d in json.loads(Path(__file__).with_name('certificate.json').read_text()):
    n=d['n'];P=verify_pages(d);F=P[0]|P[1];assert n==30 and len(F)==158
    a,x,y,c,g,h,*shell=d['labels'];J=shell[:3];R=shell[3:]
    L=set(d['left']);B=set(d['right'])
    assert L&B=={a} and set(shell+[c])==set(range(n))-(L|B)
    assert {x,g}<=L-{a} and {y,h}<=B-{a}
    sulanke(L,F);sulanke(B,F)
    assert (clique([a,x,g])|clique([a,y,h])|{edge(c,u)for u in [a,x,g]})<=F
    # K3 + C5 is six-chromatic without containing a K6.
    private=clique(J)|join(J,R)|cycle(R)
    assert (F&clique(shell))==private
    for v in shell:
        assert {edge(a,v),edge(c,v)}<=F
        assert sum(edge(i,v)in F for i in (x,y))==1
        assert sum(edge(i,v)in F for i in (g,h))==1
    # If both flags held, all shell vertices avoid the *same* four
    # distinct colours, impossible for the six-chromatic induced shell.
    def flags(w):return str(int(w[x]==w[y]))+str(int(w[g]==w[h]))
    assert set(d['modes'])=={'00','01','10'}
    for k,w in d['modes'].items():
        proper(w,F,n);assert flags(w)==k
    held=tuple(d['held']);assert held in cycle(R) and sum(held in Q for Q in P)==1
    w=d['before'];proper(w,F-{held},n);assert flags(w)=='11' and w[held[0]]==w[held[1]]
    print('30/158: two checked planar layers, exact three old match modes, held odd-cycle edge')
    for u,v in [(x,y),(g,h)]:
        def f(z):return u if z==v else z
        V=set(range(n))-{v};Q={edge(f(i),f(j))for i,j in F}
        assert all(i!=j for i,j in Q)
        adj={z:{t for t in V-{z}if edge(t,z)in Q}for z in V}
        def has_k(U,k):
            if not k:return True
            while len(U)>=k:
                z=max(U);U=U-{z}
                if has_k(U&adj[z],k-1):return True
            return False
        assert has_k(V,8) and not has_k(V,9)
