"""Portable graph, colouring and fixed-layer attachment checks. Run without -O."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
import json
from pathlib import Path
from spheres import order, spheres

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
        assert arc == start and len(walk) == 3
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

def wordcheck(n,E,w,k):
    assert len(w) == n and set(w) == set(range(k))
    assert all(w[i] != w[j] for i,j in E)

def verify_join():
    blocks = {}
    for name,S in [('X',[0,1,3,4]), ('E',[0,1,2,3])]:
        n,P,F = check_layers(name)
        edges = P[0]|P[1]
        W = list(partitions(n,edges))
        assert all(len(set(w)) == 9 for w in W)
        sig = Counter((int(w[S[0]] == w[S[1]]),int(w[S[2]] == w[S[3]])) for w in W)
        print(name, n, 'vertices',len(edges),'edges',len(W),'partitions',dict(sig))
        assert sig == ({(1,0):24,(0,1):24} if name=='X' else {(0,0):5,(1,1):2})
        maxima = [max(sum(e in edges for e in combinations(T,2))
                      for T in combinations(range(n),s)) for s in range(4,n)]
        print('  Max induced edge counts from 4 to',n-1,'vertices',maxima)
        assert all(x < 6*s-12 for s,x in enumerate(maxima,4))
        blocks[name] = (n,P,F,W)
    n,P,F,W = blocks['X']
    m,Q,G,V = blocks['E']
    assert (n,m)==(15,13)
    mapping = [0,1,3,4]+list(range(15,24))
    join = P[0]|P[1]|{order((mapping[a],mapping[b])) for a,b in Q[0]|Q[1]}
    assert len(join) == 142 > 6*24-12
    wordcheck(24,join,data['join10'],10)
    assert len(data['omit_one']) == len(join)
    for (i,j),w in zip(sorted(join),data['omit_one']):
        wordcheck(24,join-{(i,j)},w,9)
        assert w[i] == w[j]
    print('24-vertex join verified with 10 colours, 142/142 edge deletions with 9')
    # One concrete pair of K3,3 subdivisions after either permitted identification.
    S = [0,1,4,7,8,9,10]
    assert {norm(w,S) for w in W} == {(0,0,1,2,3,4,5),(0,1,2,0,3,4,5)}
    for dup,U,V in [(1,[0,10,7],[8,9,4]),(7,[0,8,1],[9,10,4])]:
        proj = {order(0 if v == dup else v for v in e) for e in P[1] if set(e)<=set(S)}
        assert all(order((i,j)) in proj for i in U for j in V)
    print('Two forced identifications on X each produce a K3,3 minor with parallel paths')
    return blocks

def sharp7(blocks):
    n,P,F = check_layers('H')
    assert n == 39
    wordcheck(n,P[0]|P[1],data['H']['colour'],9)
    assert len(set(data['H']['colour'][:7])) == 7
    assert (4,5,6) in F[0] and (0,1,2) in F[1]
    assert {(3,j) for j in [4,5,6]} <= P[0]
    assert {(0,3)} | {(i,j) for i in [1,2] for j in [3,4,5,6]} <= P[1]
    assert not {(0,j) for j in [4,5,6]} & (P[0]|P[1])
    for i,Xi in enumerate(blocks['X'][1]):
        assert {(24+a,24+b) for a,b in Xi} <= P[i]
    print('39-vertex saturated core verified, including the two faces, 12 paths along edges and distinct terminal colours')

@lru_cache(None)
def index(r):
    """A bit for every triangulation containing the given edge."""
    masks = {e:0 for e in combinations(range(r),2)}
    for i,faces in enumerate(spheres(r)):
        for f in faces:
            for e in combinations(f,2):
                masks[e] |= 1 << i
    return masks

@lru_cache(None)
def planar(r,edges):
    if r <= 4:
        return True
    if len(edges) > 3*r-6:
        return False
    bits = -1
    for e in edges:
        bits &= index(r)[e]
        if not bits:
            return False
    return True

@lru_cache(None)
def fits(r,edges,requests):
    if not planar(r,edges):
        return False
    if not requests:
        return True
    adj = [set() for _ in range(r)]
    for i,j in edges:
        adj[i].add(j)
        adj[j].add(i)
    for t,m in Counter(requests).items():
        assert len(set(t)) == 3 and set(combinations(t,2)) <= edges
        T = set(t)
        rest = set(range(r))-T
        while rest:
            todo = {rest.pop()}
            touched = set()
            while todo:
                v = todo.pop()
                touched.update(adj[v])
                todo.update(adj[v]&rest)
                rest -= adj[v]
            if T <= touched:
                m += 1
        if m > 2:
            return False
    return True

def project(S,w,D):
    labels = dict(zip(S,w))
    def remap(t):
        return order(labels[v] for v in t)
    return (frozenset(map(remap,D[0])),frozenset(map(remap,D[1])),
            order(map(remap,D[2])),order(map(remap,D[3])))

@lru_cache(None)
def complete(r,a,b,f,g):
    if not fits(r,a,f) or not fits(r,b,g):
        return False
    missing = set(combinations(range(r),2)) - (a|b)
    for k in range(len(missing)+1):
        for chosen in combinations(missing,k):
            if fits(r,a.union(chosen),f) and fits(r,b|(missing-set(chosen)),g):
                return True
    return False

def fixed(name,block,s):
    n,P,F,W = block
    exceptions = []
    count = 0
    for S in combinations(range(n),s):
        count += 1
        D = tuple(frozenset(t for t in row if set(t)<=set(S)) for row in P+F)
        patterns = sorted({norm(w,S) for w in W},key=lambda w:-max(w))
        def succeeds(d):
            return any(complete(max(w)+1,*project(S,w,d)) for w in patterns)
        if succeeds(D):
            continue
        # For every exceptional set even the projected graph on a single
        # common layer is impossible under ALL its allowed partitions.
        bad = {0,1}
        for w in patterns:
            d = project(S,w,D)
            bad &= {i for i in [0,1] if not fits(max(w)+1,d[i],d[i+2])}
        assert len(bad)==1
        layer = bad.pop()
        def necessary(j):
            must = []
            for t in sorted(D[j]):
                smaller = list(D)
                smaller[j] = D[j]-{t}
                if j<2:
                    smaller[j+2] = frozenset(f for f in D[j+2] if not set(t)<=set(f))
                if succeeds(smaller):
                    must.append(t)
            return must
        pairs = necessary(layer)
        triples = necessary(layer+2)
        assert len(pairs) >= 9
        exceptions.append(dict(block=name,S=S,layer=layer+1,
                          required_pairs=pairs,required_triples=triples,patterns=patterns))
    print(name,s,'terminals',count,'sets',len(exceptions),'exceptions')
    assert len(exceptions) == (0 if s==6 else {'X':8,'E':2}[name])
    return exceptions

if __name__=='__main__':
    blocks = verify_join()
    sharp7(blocks)
    out = []
    for name,block in blocks.items():
        for size in [6,7]:
            out += fixed(name,block,size)
    Path('exceptions.json').write_text(json.dumps(out,indent=2)+'\n')
    print('Verified all claims on the individual graphs. See exceptions.json for necessary contacts.')
