"""Replay every native drawing and complete ordinary-nine projections."""
from itertools import combinations,product
from pathlib import Path
import json
from exact import can_colour
from rotation_replay import verify_pages,edge
D=json.loads(Path(__file__).with_name('graphs.json').read_text())
K=lambda U:set(combinations(sorted(U),2))
body=K(range(5))|{(u,v)for u in range(5)for v in range(5,10)}|{edge(v,5+(v-5+1)%5)for v in range(5,10)}
r=(10,11)
def word(n,F,w):
    assert len(w)==n and all(0<=c<9 for c in w) and all(w[u]!=w[v]for u,v in F)
def colour_modes(F,flags,tests):
    flags=list(map(tuple,flags))
    got=set()
    for k,w in tests:
        word(12,F,w);assert tuple(int(w[u]==w[v])for u,v in flags)==tuple(k);got.add(tuple(k))
    assert got=={m for m in product((0,1),repeat=len(flags))if can_colour(12,F,flags,m)}
    return got
for p in D['balanced']:
    J=verify_pages(p);F=J[0]|J[1];assert F&K(range(10))==body and len(F)==57 and r in F
    flags=list(map(tuple,p['marks']))
    assert len(flags)==4
    for t in r:
        Z={u for u,v in flags if t==v};assert len(Z)==2 and K(Z)<=F
        assert {u for u in range(10)if (u,t)not in F}==Z
    assert colour_modes(F,flags,p['tests'])=={q for q in product((0,1),repeat=4)if any(q) and sum(q[:2])<=1 and sum(q[2:])<=1}
    w=p['equal_before'];word(12,F-{r},w);assert w[10]==w[11]
    print('balanced 12/57: literal two-by-two returns, eight exact states')
d=D['local'];Q=verify_pages(d);F=Q[0]|Q[1]
assert len(F)==58 and r in F and F&K(range(10))==body
assert all((u,10)in F for u in range(10))
T={u for u in range(10)if (u,11)not in F};assert len(T)==3 and K(T)<=F
assert list(map(tuple,d['slot_edges']))==[(u,11)for u in sorted(T)]
V=verify_pages(d['local_capped']);x,b=d['add'];assert b==10 and (x,11)in V[1] and all(b not in e for e in V[1])
assert Q==[V[0],V[1]|{(x,b)}]
assert colour_modes(F,d['slot_edges'],d['tests'])=={tuple(int(i==j)for i in range(3))for j in range(3)}
w=d['local_pre'];word(12,F-{r},w);assert w[10]==w[11]
print('native 12/58: one return in its literal triangle')
for a in D['charts']:
    P=verify_pages(a);E=P[0]|P[1];n=a['n'];L=[{int(u):v for u,v in m.items()}for m in a['maps']]
    assert all(m[10]==0 and m[11]==1 and set(m)==set(range(12)) for m in L)
    assert len(set().union(*(set(m.values())for m in L)))==n==10*len(L)+2
    U=[m[x]for m in L];assert U==a['clamps']
    band={edge(u,v)for u,v in zip(U,U[1:])}
    if a['ring']:band.add(edge(U[0],U[-1]))
    assert [{edge(m[u],m[v])for m in L for u,v in Q[h]}|(band if h else set())for h in (0,1)]==P
    slots=[[m[v]for v in sorted(T)]for m in L];assert slots==a['outputs']
    choices={next(i for i,z in enumerate(k)if z):w for k,w in d['tests']}
    for state in product(range(3),repeat=len(L)):
        W=[None]*n;W[0]=0;W[1]=1;clamps=[]
        for i,(S,s) in enumerate(zip(L,state,strict=True)):
            p=choices[s];rename={p[10]:0,p[11]:1}
            avoid={clamps[-1]}if clamps else set()
            if a['ring'] and i+1==len(L):avoid.add(clamps[0])
            v=p[x];assert v not in rename
            rename[v]=min(set(range(2,9))-avoid);clamps.append(rename[v])
            for c in sorted(set(p)-set(rename)):rename[c]=min(set(range(9))-set(rename.values()))
            for j in range(10):W[S[j]]=rename[p[j]]
        word(n,E,W)
        assert [s[i]for s,i in zip(slots,state,strict=True)]==[v for U in slots for v in U if W[v]==W[1]]
    word(n,E-{(0,1)},a['pre']);assert a['pre'][0]==a['pre'][1]
    if a['open_other']:verify_pages(dict(n=n,pages=[[],P[1]|{(0,1)}],rot=[[[]for _ in range(n)],a['extra_plane_rot']]))
    print('native all-return',n,len(E),len(L),'separate returning triangles and all',3**len(L),'choices')
for t in D['mounted']:
    P=verify_pages(t);F=P[0]|P[1];J=verify_pages(t['body']);z=D['charts'][t['aux']];Q=verify_pages(z);m={int(u):v for u,v in t['map'].items()}
    assert len(set(m.values()))==z['n'] and [m[0],m[1]]==t['anchors']
    assert P==[J[h]|{edge(m[u],m[v])for u,v in Q[h]}for h in (0,1)]
    r=tuple(t['anchors']);word(t['n'],F,t['word9']);word(t['n'],F-{r},t['pre']);assert t['pre'][r[0]]==t['pre'][r[1]]
    print('native sparse reserved mount',t['n'],len(F),r)
