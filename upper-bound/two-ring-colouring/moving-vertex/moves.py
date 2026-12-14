from collections import deque,Counter
from itertools import combinations
from pathlib import Path
import json
from sphere import triangulation

def relabel(Q,f):
    assert sorted(f)==list(range(len(Q)))
    inv=[0]*len(f)
    for i,x in enumerate(f):
        inv[x]=i
    return [{inv[z] for z in Q[y]} for y in f]

def inputs():
    data=json.loads(Path(__file__).with_name('example.json').read_text())
    P=triangulation(data['level'])
    return P,relabel(P,data['permutation']),data

def union(P,Q):
    assert len(P)==len(Q)
    assert all(not p&q for p,q in zip(P,Q))
    return [p|q for p,q in zip(P,Q)]

def proper(G,c):
    return len(G)==len(c) and all(c[i]!=c[x] for i in range(len(c)) for x in G[i])

def simple_faces(P):
    # Only used on examples with no separating triangles. Each edge has
    # exactly its two facial opposites as common neighbours in that layer.
    T=[]
    for v,p in enumerate(P):
        table={}
        for x in p:
            pair=tuple(sorted(p&P[x]))
            assert len(pair)==2
            table[x]=pair
        ring=[min(p)]
        prev=None
        for _ in range(len(p)-1):
            u=ring[-1]
            w=next(z for z in table[u] if z!=prev)
            prev=u
            ring.append(w)
        assert set(ring)==p and ring[0] in table[ring[-1]]
        T.append(table)
    return T

def opposing(P,Q):
    union(P,Q)
    return [a|b for a,b in zip(simple_faces(P),simple_faces(Q))]

def inspect(G,opp,exterior):
    n=len(G)
    A=set(range(n))-set(exterior)
    def spoiled(v):
        return {u for u,(x,y) in opp[v].items() if y in G[x]}
    mu={}
    for v in A:
        assert len(G[v]) in (11,12)
        a=len(G[v]-A)
        c=len(spoiled(v)&A)
        mu[v]=(11 if len(G[v])==11 else 2)-3*a-c
    donors={v for v in A if mu[v]>=2}
    bad={v for v in A if mu[v]<0 and
            not (len(G[v])==12 and mu[v]==-1 and len(G[v]&donors)>=8)}
    hard=set(A)
    while hard:
        v=hard.pop()
        H={v}
        q=[v]
        while q:
            x=q.pop()
            for y in G[x]&hard:
                hard.remove(y)
                H.add(y)
                q.append(y)
        if not any(x in donors and len(G[x])==11 for x in H):
            bad.update(H)
    return dict(sorted(Counter(mu.values()).items())),bad

def bounded13(G,opp):
    if max(map(len,G))>13:
        return False
    for v,row in enumerate(opp):
        h={u for u in G[v] if len(G[u])==13}
        c=h|{u for u,(x,y) in row.items() if y in G[x]}
        if len(G[v])==13:
            if len(h)>1:return False
        elif len(c)+len(h)>(10 if len(G[v])==11 else 2):
            return False
    return True

def slides(G,c,cap=100000):
    assert proper(G,c) and c.count(-1)==1
    queue=deque([(tuple(c),[])])
    seen={tuple(c)}
    while queue and len(seen)<cap:
        c,path=queue.popleft()
        x=c.index(-1)
        counts=Counter(c[y] for y in G[x])
        spare=set(range(11))-counts.keys()
        if spare:
            fill=min(spare)
            result=list(c)
            result[x]=fill
            assert proper(G,result)
            return path,x,fill,result
        for y in sorted(G[x]):
            if counts[c[y]]!=1:continue
            d=list(c)
            d[y],d[x]=d[x],d[y]
            d=tuple(d)
            if d not in seen:
                seen.add(d)
                queue.append((d,path+[y]))
    raise RuntimeError('Search limit or no slide-only path')

if __name__=='__main__':
    P,Q,data=inputs()
    G=union(P,Q)
    opp=opposing(P,Q)
    print(inspect(G,opp,[]))
    print(bounded13(G,opp))
    print(slides(G,data['locked'])[:3])
