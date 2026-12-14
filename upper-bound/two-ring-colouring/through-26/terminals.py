"""Portable graph, colouring and fixed-layer attachment checks. Run without -O."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
import json
from pathlib import Path

def order(it):
    return tuple(sorted(it))

if not __debug__:
    raise SystemExit("Use Python with assertions enabled.")
data = json.loads(Path(__file__).with_name('graphs.json').read_text())

def sphere(n, edges, rows):
    assert len(rows) == n and len(edges) == 3*n-6
    darts = set()
    for i,row in enumerate(rows):
        assert row and len(set(row)) == len(row)
        darts.update((i,j) for j in row)
    assert darts == edges | {(j,i) for i,j in edges}
    reached = {0}
    for _ in range(n):
        reached |= {v for u in reached for v in rows[u]}
    assert len(reached) == n
    faces = set()
    while darts:
        start = arc = next(iter(darts))
        walk = []
        while arc in darts:
            darts.remove(arc)
            i,j = arc
            walk.append(i)
            arc = (j, rows[j][rows[j].index(i)-1])
        assert arc == start and len(walk) == 3 and len(set(walk)) == len(walk)
        faces.add(order(walk))
    assert n - len(edges) + len(faces) == 2
    return faces

def check_layers(key):
    d = data[key]
    n = d['n']
    assert len(d['layers']) == len(d['rotation']) == 2
    pages,faces = [],[]
    for p,rotation in zip(d['layers'],d['rotation']):
        edges = set(map(tuple,p))
        assert len(edges) == len(p)
        assert all(0 <= a < b < n for a,b in edges)
        pages.append(edges)
        faces.append(sphere(n, edges, rotation))
    assert not pages[0] & pages[1]
    return n, pages, faces

def partitions(n,edges):
    """One representative for each partition into at most nine independent sets."""
    adj = [set() for i in range(n)]
    for a,b in edges:
        adj[a].add(b)
        adj[b].add(a)
    c = {}
    def dfs(k):
        if len(c) == n:
            yield tuple(c[i] for i in range(n))
            return
        free = set(range(n))-c.keys()
        used = {i:{c[j] for j in adj[i] if j in c} for i in free}
        v = max(free,key=lambda i:(len(used[i]), len(adj[i]&free), -i))
        for x in range(min(k+1,9)):
            if x not in used[v]:
                c[v] = x
                yield from dfs(max(k,x+1))
                del c[v]
    yield from dfs(0)

def norm(w,S):
    remap = {}
    return tuple(remap.setdefault(w[v],len(remap)) for v in S)

def certificate_key(r,L):
    return str((r,)+tuple(order(x) for x in L))

def check_rotation(r,edges,trips,rows):
    # Connected simple graph, includes a fresh centre per ordered request.
    n=r+len(trips)
    assert n==len(rows)
    for i,row in enumerate(rows):
        assert row and len(set(row))==len(row)
        assert all(0<=j<n and i!=j and i in rows[j] for j in row)
    assert all(j in rows[i] for i,j in edges)
    for i,t in enumerate(trips):
        assert len(set(t))==3 and set(t)<=set(range(r))
        assert set(combinations(t,2))<=set(edges)
        assert set(rows[r+i])==set(t)
    seen={0}
    for _ in range(n):
        seen.update({j for i in seen for j in rows[i]})
    assert len(seen)==n
    darts={(i,j) for i,row in enumerate(rows) for j in row}
    e=len(darts)//2
    faces=0
    while darts:
        faces+=1
        a=b=next(iter(darts))
        while b in darts:
            darts.remove(b)
            x,y=b
            b=(y,rows[y][rows[y].index(x)-1])
        assert b==a
    assert n-e+faces==2

def verifier():
    proofs=json.loads(Path('drawings.json').read_text())
    checked=set()
    def positive(r,L):
        if r<=2:
            assert not L[2] and not L[3]
            return True
        k=certificate_key(r,L)
        if k not in proofs:
            return False
        if k not in checked:
            R=proofs[k]
            assert len(R)==2
            for j in (0,1):
                check_rotation(r,L[j],order(L[j+2]),R[j])
            assert all(i in R[0][j] or i in R[1][j] for i,j in combinations(range(r),2))
            checked.add(k)
        return True
    return positive,checked,proofs

def project(S,w,D,I):
    ranks={x:i for i,x in enumerate(sorted(I))}
    d={v:ranks[x] for v,x in zip(S,w) if x in ranks}
    def group(A):
        return [order(d[v] for v in e) for e in A if set(e)<=d.keys()]
    return tuple(frozenset(group(A)) if j<2 else order(group(A)) for j,A in enumerate(D))

def packs(t,L):
    def one(i):
        return [(set(e),None) for e in L[i]]+[(set(f),(i,j)) for j,f in enumerate(L[i+2])]
    choices={(a,b) for p,a in one(0) for q,b in one(1) if len(p|q)==t}
    assert (None,None) not in choices
    @lru_cache(None)
    def go(U):
        return max([0]+[1+go(U|(frozenset((x,y))-{None})) for x,y in choices
                        if x not in U and y not in U])
    return go(frozenset())

def describe(S,w):
    return ' '.join('='.join(map(str,[a for i,a in enumerate(S) if w[i]==x]))
                    for x in sorted(set(w)) if w.count(x)>1) or 'distinct'

def plate(S,D,R):
    # Triangulations may duplicate edges or contain unused edges.
    assert len(R)==2
    P=[]
    for j,rows in enumerate(R):
        assert len(rows)==10
        Q={(u,v) for u,row in enumerate(rows) for v in row if u<v}
        assert all(0<=a<b<10 for a,b in Q)
        F=sphere(10,Q,rows)
        for Y,X in [(D[j],Q),(D[j+2],F)]:
            assert {order(S.index(a) for a in f) for f in Y}<=X
        P.append(Q)
    assert all(e in P[0]|P[1] for e in combinations(range(10),2) if max(e)>=7)

def check():
    positive,checked,proofs=verifier()
    assert [x['id'] for x in data['rows']]==[1,2,3,6,9,10]
    for x in data['rows']:
        n,P,F=check_layers(x['block'])
        S=x['S']
        assert S==sorted(set(S)) and len(S)==7 and set(S)<=set(range(n))
        D=[frozenset(t for t in M if set(t)<=set(S)) for M in P+F]
        W={norm(w,S) for w in partitions(n,P[0]|P[1])}
        induced={tuple(S.index(i) for i in e) for e in D[0]|D[1]}
        A={norm(w,range(7)) for w in partitions(7,induced)}
        assert W<A and all(len(set(w)) in [5,6] for w in W)
        outside=A-W
        unresolved=set()
        for w in sorted(outside):
            if not positive(len(set(w)),project(S,w,D,set(w))):
                unresolved.add(w)
        if unresolved:
            assert len(unresolved)==1
            assert unresolved=={w for w in outside if len(set(w))<=6}
            plate(S,D,x['plate'])
        print('Row',x['id'],x['block'],S)
        print('  Block patterns   ',sorted(describe(S,w) for w in W))
        print('  Exterior patterns',sorted(describe(S,w) for w in outside))
        # Splitting either occurrence of a repeated pair into a fresh colour.
        locks=[]
        for w in sorted(outside):
            assert len(set(w))<9
            for i,j in combinations(range(7),2):
                if w[i]!=w[j]:
                    continue
                q=list(w)
                q[i]=max(w)+1
                if norm(q,range(7)) in W:
                    locks.append((S[i],S[j],9-len(set(w))))
        print('  Locked pairs and number of spare colours',locks)
        assert sorted(d for _,_,d in locks)==([4] if x['id'] in (1,3) else [4,4])
        left=Counter()
        for w in sorted(W):
            r=len(set(w))
            for t in range(r+1):
                for I in combinations(range(r),t):
                    L=project(S,w,D,I)
                    if positive(t,L):
                        continue
                    assert t>=5
                    H=[frozenset(e for f in L[i+2] for e in combinations(f,2)) for i in [0,1]]
                    if t==5:
                        assert positive(t,H+list(L[2:]))
                    bound=packs(t,L)
                    assert bound<9-t
                    left[t,bound]+=1
        print('  Remaining (roles, capacity)',dict(left))
    assert checked==set(proofs)
    print(len(checked),'pairs of rotations checked, plus four ten-site auxiliary drawings')
if __name__=='__main__':
    check()
