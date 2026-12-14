"""Portable graph, colouring and fixed-layer attachment checks. Run without -O."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
import json
from pathlib import Path
from templates import build

def order(it):
    return tuple(sorted(it))

if not __debug__:
    raise SystemExit("Use Python with assertions enabled.")
data = json.loads(Path(__file__).with_name('blocks.json').read_text())

def sphere(n, edges, rows):
    assert len(rows) == n and len(edges) <= 3*n-6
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
        assert arc == start and len(walk) in (3,4) and len(set(walk)) == len(walk)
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
    n,P,F = check_layers('X')
    h,Q,T = check_layers('Y')
    assert (n,h)==(15,12)
    assert len(P[0]|P[1])==78 and len(Q[0]|Q[1])==59
    E=P[0]|P[1]
    maxima=[max(sum(e in E for e in combinations(T,2))
                for T in combinations(range(n),s)) for s in range(3,n)]
    assert maxima==[3,6,10,15,21,28,35,43,48,54,61,69]
    assert all(v<6*s-12 for s,v in enumerate(maxima,3))
    print('Maximum induced edge counts for X at orders 3 to 14', maxima)
    U=list(partitions(n,E))
    W=list(partitions(h,Q[0]|Q[1]))
    assert len(U)==48 and len(W)==6 and all(len(set(w))==9 for w in U+W)
    print('Both planar splits verified. X has 48 colour partitions and Y has 6.')
    mapping=data['map3110']
    assert sorted(mapping)==list(range(n))
    assert {order(mapping[v] for v in e) for e in build((3,1,1,0))} == P[0]|P[1]
    assert {mapping[0],mapping[1]}=={0,1} and {mapping[2],mapping[3]}=={3,4}
    assert Counter((w[0]==w[1],w[3]==w[4])for w in U)=={(True,False):24,(False,True):24}
    print('The 3110 graph with its marked pairs is X, with verified mode counts 24 and 24.')
    assert [q['row'] for q in data['tests']]==[4,5,7,8]
    for d in data['tests']:
        S,I=d['terminals'],d['image']
        assert len(set(S))==len(set(I))==len(S)==len(I)==7
        m=dict(zip(S,I))
        W1={norm(w,S)for w in U}
        W2={norm(w,I)for w in W}
        assert W1==W2
        for j in (0,1):
            for source,dest in [(P[j],Q[j]),(F[j],T[j])]:
                assert {order(m[v]for v in t) for t in source if set(t)<=set(S)} <= dest
        print('Row',d['row'],'exact signature',sorted(W1),'and both sets of contacts verified')
    assert all((w[6]==w[2]) != (w[6]==w[8]) for w in W)
    assert {w[6]==w[2] for w in W}=={True,False}


def check_rows():
    pairs = {1:[(0,1),(3,4)],2:[(0,1),(3,4)],3:[(0,7),(4,5)],
             6:[(0,7),(4,5)],9:[(0,5),(5,6),(4,6)],10:[(3,6),(5,6),(5,7)]}
    assert len(data['all_rows'])==10
    for i,record in enumerate(data['all_rows'],1):
        S=record['S']
        n,P,_=check_layers(record['block'])
        W=list(partitions(n,P[0]|P[1]))
        assert {norm(w,S)for w in W}==set(map(tuple,record['patterns']))
        if i in pairs:
            assert all(u in S and v in S for u,v in pairs[i])
            assert all(sum(w[u]==w[v] for u,v in pairs[i])==1 for w in W)
        else:
            assert any(t['row']==i and t['terminals']==S for t in data['tests'])
    print('All ten original signatures rechecked. Pair tests verified for rows 1, 2, 3, 6, 9 and 10.')

if __name__=='__main__':
    main()
    check_rows()
