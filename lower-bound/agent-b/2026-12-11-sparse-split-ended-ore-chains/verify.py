#!/usr/bin/env python3
"""Independent rotations, exact chromatic ranks and source selector checks."""
import itertools
import json
from pathlib import Path
from rotation_replay import edge,verify_pages

def words(n,edges,k):
    adj=[set() for _ in range(n)]
    for u,v in edges:
        adj[u].add(v);adj[v].add(u)
    at=[-1]*n
    def walk(left,used):
        if not left:
            yield tuple(at);return
        seen={v:{at[u] for u in adj[v] if at[u]>=0} for v in left}
        v=max(left,key=lambda v:(len(seen[v]),len(adj[v]),v))
        for c in range(min(k,used+1)):
            if c not in seen[v]:
                at[v]=c
                yield from walk(left-{v},max(c+1,used))
        at[v]=-1
    yield from walk(set(range(n)),0)

def K(a):
    return set(itertools.combinations(sorted(a),2))

def has_clique(F,V,k):
    A={u:set()for u in V}
    for u,v in F:A[u].add(v);A[v].add(u)
    def sub(U,d):
        if not d:return True
        while len(U)>=d:
            u=min(U);U=U-{u}
            if sub(A[u]&U,d-1):return True
        return False
    return sub(set(V),k)

def linked(G,u,v,S,n):
    A={z:set()for z in range(n) if z not in S}
    for a,b in G:
       if a in A and b in A:A[a].add(b);A[b].add(a)
    Q=[u];V={u}
    for k in Q:
       for l in A[k]-V:V.add(l);Q.append(l)
    return v in V

def target(z,verified):
    F=K(range(8));n=8
    for k,s in enumerate(z['trace']):
       (u,v)=s['old_edge'];x=s['split'];B=set(s['left']);G={tuple(e)for e in s['source_edges']}
       m=max(max(e)for e in G)+1;M={int(i):j for i,j in s['private'].items()}
       assert (u,v) in F and x not in M and set(M)==set(range(m))-{x}
       assert set(M.values())==set(range(n,n+m-1))
       N={a if b==x else b for a,b in G if x in (a,b)}
       assert B<N and B
       if G!=K(range(8)):
          h=tuple(sorted(G))
          if h not in verified:
             assert next(words(m,G,7),None) is None
             assert next(words(m,G,8),None) is not None
             verified.add(h)
       S={u,v}
       F.remove((u,v))
       for a,b in G:
          if x in (a,b):
             j=a if b==x else b
             F.add(edge(u if j in B else v,M[j]))
          else:F.add(edge(M[a],M[b]))
       n+=m-1
    assert F=={tuple(e)for e in z['body']}
    assert not has_clique(F,range(n),7)
    E=F|{(u,v)for u in range(n)for v in (n,n+1)}|{(n,n+1)}
    assert z['n']==n+2 and E=={tuple(e)for e in z['edges']} and len(E)<=6*(n+2)-12
    w=z['word10'];assert len(w)==n+2 and all(0<=c<10 for c in w)and all(w[u]!=w[v]for u,v in E)
    # At every step an assumed 7-colouring makes the removed-edge endpoints
    # equal, otherwise it colours the preceding graph. Unsplit the fresh
    # vertex to obtain a 7-colouring of its rank-eight source. Thus the final
    # body needs at least eight, and the two adjacent universal poles add two.
    print(n+2,len(E),'exact ten by reconstruction; no planar split claimed')

def tile(d):
    F=verify_pages(d);n=d['n'];p,q=d['apex'];u,v=d['input'][:2];a,b=d['output'][:2]
    assert p!=q and edge(p,q)in F
    assert all(edge(w,z)in F for w in range(n)if w not in(p,q)for z in(p,q))
    assert edge(u,v)not in F and edge(a,b)not in F
    if d['tile']=='central':
        assert F==K(range(10))-{edge(u,v),edge(a,b)}
    else:
        W=set(range(n))-{p,q,u,v}
        assert len(W)==7 and K(W)-F=={edge(a,b)}
        assert all((edge(w,u)in F)!=(edge(w,v)in F)for w in W)
    if type(d['capmode']) is list:
        for X,i in zip([d['input'],d['output']],d['capmode'],strict=True):
           if i>=0:assert not linked({tuple(e)for e in d['pages'][i]},*X[:2],{p,q},n)
    print('native tile',d['tile'],n,len(F),d['capmode'])

def end(d):
    F=verify_pages(d);n=d['n'];u,v,p,q=d['portal']
    W=sorted(set(range(n))-{u,v,p,q});M={w:i for i,w in enumerate(W)}
    H={edge(M[a],M[b])for a,b in F if a in M and b in M}
    assert n==13 and len(F)==63 and len(H)==31
    assert next(words(9,H,6),None) is None
    assert next(words(9,H,7),None) is not None
    assert edge(p,q)in F
    assert all(edge(a,b)in F for a in [p,q]for b in W+[u,v])
    assert all((edge(w,u)in F)!=(edge(w,v)in F)for w in W)
    assert edge(u,v)not in F
    w=d['word9'];assert len(w)==n and all(0<=i<9 for i in w) and all(w[a]!=w[b]for a,b in F)
    S=set(d['extra_shared_separator']);assert len(S)==2 and S<=set(W)
    assert all(linked({tuple(e)for e in P},u,v,{p,q},n) for P in d['pages'])
    assert all(not linked({tuple(e)for e in P},u,v,{p,q}|S,n) for P in d['pages'])
    # The seven-chromatic core and the two poles force the port colours apart:
    # if u,v agreed, every core site would miss that hue as well as the poles.
    print('native terminal inequality',n,len(F),'two extra real sites separate both local returns')

if __name__=='__main__':
    D=json.loads(Path(__file__).with_name('certificate.json').read_text())
    verified=set()
    for z in D['targets']:target(z,verified)
    for t in D['native_local_tiles']:tile(t)
    for a in D['native_local_ends']:end(a)
