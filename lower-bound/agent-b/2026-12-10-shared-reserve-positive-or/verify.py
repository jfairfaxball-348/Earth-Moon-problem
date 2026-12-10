from collections import Counter
from itertools import combinations
from pathlib import Path
from rotation import rotation, e
import json

D=json.loads(Path(__file__).with_name('certificate.json').read_text())

def read(d):
    n=d['n']
    P=[set(map(tuple,p)) for p in d['pages']]
    assert not P[0]&P[1]
    assert all(len(r)==n for r in d['rot'])
    for r,p in zip(d['rot'],P,strict=True):
        rotation(r,p)
    return P

def enumerate_words(n,E,cl,k=9):
    assert all(e(a,b) in E for a,b in combinations(cl,2))
    N=[set() for _ in range(n)]
    for a,b in E:
        N[a].add(b)
        N[b].add(a)
    w=[-1]*n
    for i,v in enumerate(cl):
        w[v]=i
    order=sorted(set(range(n))-set(cl),key=lambda v:(-len(N[v]&set(cl)),-len(N[v]),v))
    def dfs(j):
        if j==len(order):
            yield tuple(w)
            return
        v=order[j]
        for c in set(range(k))-{w[u] for u in N[v]}:
            w[v]=c
            yield from dfs(j+1)
            w[v]=-1
    yield from dfs(0)

def mask(w,flags):
    return sum((w[u]==w[v])<<j for j,(u,v) in enumerate(flags))

def projection(d,E,cl,flags,expected):
    n=d['n']
    assert Counter(mask(w,flags) for w in enumerate_words(n,E,cl))==expected
    words=d['words']
    for k,w in words.items():
        assert len(w)==n and set(w)==set(range(9))
        assert int(k)==mask(w,flags) and all(w[u]!=w[v] for u,v in E)

A=read(D['A_fold'])
E0=A[0]|A[1]
assert len(E0)==54
# The 11-vertex subgraph left after deleting the guards is K6 join C5.
old=set(range(11)); missing={e(u,v)for u,v in combinations(sorted(old),2)}-E0
rim={v for f in missing for v in f}
assert len(rim)==len(missing)==5
assert all(sum(v in f for f in missing)==2 for v in rim)
# A simple 2-regular graph on five vertices is one 5-cycle; so is its complement.
assert D['flags']==[[2,11],[2,12]]
for j,T in enumerate(D['targets']):
    P=read(T)
    E=P[0]|P[1]
    assert T['n']==13 and list(map(len,P))==[33,33]
    assert E==E0|set(map(tuple,T['added'])) and len(T['added'])==12
    assert all(e(u,v)not in E for u,v in [[2,11],[2,12],[11,12]])
    C=T['clique']
    projection(T,E,C,D['flags'],{1:2,2:2,3:5})
    # Edge critical for this relation, not a claim of nine-criticality.
    wdel=T['ablation_words']
    assert set(wdel)=={f'{u},{v}' for u,v in E}
    for (u,v) in E:
        w=wdel[f'{u},{v}']
        assert len(w)==13 and set(w)<=set(range(9))
        assert mask(w,D['flags'])==0
        assert all(w[a]!=w[b] for a,b in E-{(u,v)})
    print('native edge-critical OR2',j,list(map(len,P)),len(wdel),'ablation words')
    J=T['split']
    Q=read(J)
    assert J['n']==14 and J['flags']==[[2,11],[2,12],[11,13]]
    h=J['split_phase']
    assert Q[h]=={e(13 if a==11 else a,13 if b==11 else b)for a,b in P[h]}
    assert Q[1-h]==P[1-h]
    assert all(11 not in f for f in Q[h]) and all(13 not in f for f in Q[1-h])
    projection(J,Q[0]|Q[1],J['clique'],J['flags'],{0:40,1:8,2:98,3:20,5:2,6:2,7:5})
    print('exact quiet negative alias on shared reserve',j)

C=D['two_pairs']
J=C['tile']
R=read(J)
parent=read(D['targets'][0])
assert J['n']==15 and J['flags']==[[2,11],[2,12],[11,13],[2,14]]
for h,p in enumerate(parent):
    m={v:13 if v==11 and h==J['guard_phase'] else 14 if v==2 and h==J['reference_phase'] else v for v in range(13)}
    assert R[h]=={e(m[u],m[v]) for u,v in p}
projection(J,R[0]|R[1],J['clique'],J['flags'],{int(k):v for k,v in J['counts'].items()})
assert set(map(int,J['counts']))==set(range(16))-{12}
P=read(C)
M={int(u):v for u,v in C['identification'].items()}
assert len(M)==15 and set(M.values())&set(range(15))=={2,11,13,14}
assert M[2]==14 and M[14]==2 and M[11]==13 and M[13]==11
assert C['watchers']==[12,M[12]] and C['neg']==[2,13]
for h,p in enumerate(P):
    assert p==R[h]|{e(M[u],M[v])for u,v in R[h]}|({tuple(C['watchers'])}if h==C['watcher_phase']else set())|({tuple(C['neg'])}if h==C['neg_phase']else set())
F=P[0]|P[1]
assert len(F)==134 and C['n']==26
assert all(e(*f) not in F for f in ((11,13),(2,14)))
# If both aliases agree, both positive clauses say the shared guard
# hue matches the reserve OR their own watcher matches the reserve.
# The disjoint negative chord precludes the first option; watcher
# adjacency precludes the second option being true in both copies.
flags=[(11,13),(2,14)]
assert set(C['words'])=={'0','1','2'}
for k,w in C['words'].items():
    assert len(w)==26 and set(w)==set(range(9))
    assert int(k)==mask(w,flags) and all(w[a]!=w[b]for a,b in F)
w=C['proper8']
assert len(w)==26 and set(w)==set(range(8)) and all(w[a]!=w[b]for a,b in F)
assert len(J['clique'])==8
print('exact-eight two-layer NAND of two disjoint comparisons',list(map(len,P)),sorted(C['words']))

# In an eight-palette the double-split tile itself admits neither input equality.
assert Counter(mask(w,flags) for w in enumerate_words(15,R[0]|R[1],J['clique'],8))=={0:320}

def partition(w):
    d={}
    return tuple(d.setdefault(c,len(d)) for c in w)

ports=[2,11,13,14]
for k in (8,9):
    rows=C['orbits'][str(k)]
    got=set()
    for p,w in rows:
        assert len(w)==26 and set(w)<=set(range(k)) and all(w[a]!=w[b]for a,b in F)
        assert partition([w[v]for v in ports])==tuple(p)
        got.add(tuple(p))
    expected=set()
    # Fixed cross-root edge separates ports 0 and 2. The guards
    # are positions 1 and 2; the reserves are positions 0 and 3.
    from itertools import product
    for words in product(range(4),repeat=4):
        if words[0]==words[2]:continue
        x,y=words[1]==words[2],words[0]==words[3]
        if (x and y) or (k==8 and (x or y)):continue
        expected.add(partition(words))
    assert got==expected and len(got)==(5 if k==8 else 9)
    print('exact full four-terminal partitions',k,len(got))
