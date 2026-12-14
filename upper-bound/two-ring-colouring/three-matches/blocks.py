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

def main():
    from matrices import build
    for name in ('X','1011','1101','E'):
        n,P,F=check_layers(name)
        E=P[0]|P[1]
        W=list(partitions(n,E))
        assert n==(15 if name=='X' else 13)
        assert len(W)=={'X':48,'1011':7,'1101':8,'E':7}[name]
        assert all(len(set(w))==9 for w in W)
        if name=='X':
            modes=Counter((w[0]==w[1],w[3]==w[4]) for w in W)
            assert modes=={(True,False):24,(False,True):24}
        elif name=='E':
            m=data['E_map']
            assert sorted(m)==list(range(13)) and m[:4]==[0,5,6,4]
            assert {order(m[i] for i in e) for e in build((1,0,1,1))}==E
            print('Marked isomorphism from 1011 to E verified')
            continue
        else:
            assert E==build(tuple(map(int,name)))
            modes=Counter(tuple(i for i in range(3) if w[i]==w[i+1]) for w in W)
            assert modes=={(0,):2,(1,):len(W)-4,(2,):2}
        print(name,n,'vertices',len(E),'edges',len(W),'partitions',dict(modes))
        maxima=[max(sum(e in E for e in combinations(T,2))
                    for T in combinations(range(n),s)) for s in range(3,n)]
        print('  induced maxima',maxima)
        assert all(v<6*s-12 for s,v in enumerate(maxima,3))
        assert all(any(w[a]==w[b] for w in W)
                   for a,b in set(combinations(range(n),2))-E)
        assert all(sum(x>=3 for x in Counter(w).values())<=1 for w in W)
        C=[t for t in combinations(range(n),3) if set(combinations(t,2))<=E]
        tags={tuple(order(w[i] for i in t) for w in W) for t in C}
        assert len(tags)==len(C)
        print('  verified all nonedges, class sizes and',len(C),'triangle signatures')
if __name__=='__main__':
    main()
