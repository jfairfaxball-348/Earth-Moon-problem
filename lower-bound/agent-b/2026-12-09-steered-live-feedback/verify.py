"""Replay the steered spare-return carrier without a SAT solver."""
from itertools import combinations,product
from pathlib import Path
import json

def e(a,b):return tuple(sorted((a,b)))
def clique(V):return set(combinations(sorted(V),2))
def edges(v):return set(map(tuple,v))
def globe(rot,E):
    n=len(rot)
    D={(u,v)for u,row in enumerate(rot)for v in row}
    assert len(D)==sum(map(len,rot))
    assert all(0<=v<n and u!=v and (v,u) in D for u,v in D)
    assert {e(u,v)for u,v in D}==E
    unused=set(range(n))
    while unused:
        s=min(unused);Q=[s];V={s}
        for u in Q:
            for v in rot[u]:
                if v not in V:V.add(v);Q.append(v)
        unused-=V
        A={(u,v)for u in V for v in rot[u]}
        m=len(A)//2;f=int(not A)
        while A:
            d=u,v=min(A)
            while (u,v)in A:
                A.remove((u,v))
                u,v=v,rot[v][(rot[v].index(u)+1)%len(rot[v])]
            assert (u,v)==d
            f+=1
        assert len(V)-m+f==2

root=Path(__file__).parent
J=json.loads(root.joinpath('certificate.json').read_text())
def M(m):return {int(k):v for k,v in m.items()}
def actual(z,n,m):
    U=set(z['labels']);P=list(map(edges,z['pages']))
    assert len(U)==n and not P[0]&P[1] and sum(map(len,P))==m
    for r,p in zip(z['rot'],P):globe(r,p);assert all(a in U and b in U for a,b in p)
    return U,P
def flags(T,w):return sum((w[a]==w[b])<<i for i,(a,b)in enumerate(T))
U,P=actual(J['base'],128,694)
V,Q=actual(J['extended'],136,742)
E=P[0]|P[1];F=Q[0]|Q[1]
f=M(J['fork_map']);s=M(J['source_map']); b=M(J['tile_map']);c=J['tile']
p=[[f[u],f[v]]for u,v in J['fork_ports']]
assert p==[[79,80],[79,85],[86,87],[88,89]]
assert set(f.values())-{f[26]}<=U and f[26] not in U
K={f[u]for u in range(10)}
assert E&clique(K)==clique(K)-{e(*t)for t in p}
T=[[b[u],b[v]]for u,v in c['ports']]
assert T==[[90,127],[129,130],[131,132]] and U&set(b.values())=={90,127}
assert V==U|set(b.values())
C=[edges(z)for z in c['pages']]
assert C[0]|C[1]==clique(range(10))-{e(*t)for t in c['ports']}
for h in (0,1):assert P[h]|{e(b[u],b[v])for u,v in C[h^J['tile_phase']]}<=Q[h]
head=J['head'];assert head==18
assert {e(head,90),e(head,125)}<=E
assert all(any(e(head,u) in F for u in t)for t in T[1:])
assert all(e(127,u) in F for u in sum(T[1:],[]))
frame=clique(range(5))|{e(a,b)for a,b in product(range(5),range(5,10))}|{(5,6),(6,7),(7,8),(8,9),(5,9)}
def word(w,G,W,mask):
    assert all(0<=w[u]<9 for u in W)
    assert all(w[u]!=w[v]for u,v in G)
    assert flags(p,w)==1<<i and flags(J['signed'],w)==(384 if i else 65)
    if G==F:
        assert flags(T,w)==mask<<1
        assert all(w[u]!=w[head] for j,t in enumerate(T[1:]) if mask>>j&1 for u in t)
for i,old in enumerate(J['lane_map']):
    m={u:(90 if v==26 else f[v])for u,v in M(old).items()}
    assert [m[u]for u in (0,16)]==p[i]
    A={m[u]for u in range(10)}
    assert {e(m[u],m[v])for u,v in frame}<=E
    r={m[v]:m[0] if v==16 else m[v] for v in s.values()}
    # After the active pair agrees, the local colour problem is
    # K11 minus a complement P4; exactly its end pairs must repeat.
    L=set(r.values());assert len(L)==11
    G={e(r[u],r[v])for u,v in E if u in r and v in r}
    assert G==clique(L)-{e(m[s[u]],m[s[v]])for u,v in [(7,10),(7,9),(9,11)]}
    R={m[s[7]],m[s[10]]}
    assert R==({90,107} if not i else {125,127})
    assert all(any(e(y,x)in E or (x==m[0] and e(y,m[16])in E)for y in R)for x in A)
    assert any(e(head,y) in E for y in R)
    assert {(107,127),(90,125)}<=E
    # If both fork escapes differ, exactly one lane is active, and
    # 90 != 127: left gives 90=107, right gives 125=127. Thus the
    # transported clause must agree at one of its two output pairs.
    # Each agreed pair avoids the head hue by a literal comparison.
    D=json.loads(root.joinpath(f'words-{i}.json').read_text())
    H=A-{v for v in A if e(head,v)in E}
    assert len(H)==8 and H==A-{v for v in A if e(head,v)in F}
    for n,G,W in [('base',E,U),('extended',F,V)]:
        assert set(map(int,D[n]))==H
        for s0,masks in D[n].items():
            assert set(map(int,masks))==({0}if n=='base' else {1,2,3})
            for k,w in masks.items():
                word(w,G,W,int(k)); assert w[int(s0)]==w[head]
                assert len({w[u]for u in R})==1 and w[min(R)] not in {w[v]for v in A}
    # In the right arm, input 127 is the unique spare outside A.
    # Both output pairs are adjacent to it. Thus when an output
    # agrees, its hue belongs to A, and a literal contact excludes
    # the named site. For the left arm use the same argument at 90.
    for j,t in enumerate(T[1:]):
        candidates=A-{u for u in A if any(e(u,x) in F for x in t)}
        assert set(map(int,D['marginal'][j]))==candidates
        for x,w in D['marginal'][j].items():
            word(w,F,V,flags(T,w)>>1);assert w[t[0]]==w[t[1]]==w[int(x)]
    print('active lane',i,'head returns',len(H),'joint feedback modes',sum(map(len,D['extended'].values())),
          'named output sites',[[int(u)for u in z]for z in D['marginal']])
