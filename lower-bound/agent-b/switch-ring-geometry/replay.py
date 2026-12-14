"""Standalone checks for the two pinned Agent A packets and native switch certificates."""
import base64,gzip,itertools as I,json,sys
from functools import lru_cache
from pathlib import Path

def edge(u,v): return (min(u,v),max(u,v))
def pairs(S): return set(I.combinations(sorted(S),2))
def read(p):
    s=Path(p).read_text()
    return json.loads(gzip.decompress(base64.b85decode(''.join(s.split())))) if p.endswith('.b85') else json.loads(s)
def graph(d):
    E={tuple(e) for e in d['edges']};n=d['n']
    assert len(E)==len(d['edges']) and all(0<=u<v<n for u,v in E)
    return E
def word(w,E,n,k):
    assert len(w)==n and all(0<=v<k for v in w) and all(w[u]!=w[v] for u,v in E)
def matching(V,F):
    adj={u:{v for v in V if edge(u,v) in F} for u in V}
    @lru_cache(None)
    def best(U):
        if not U:return 0
        a=min(U);T=U-{a}
        return max([best(T)]+[1+best(T-{b}) for b in adj[a]&T])
    return best(frozenset(V))
def switch(d):
    n=d['n'];V=set(range(n));x=d.get('center',d.get('output'));a,b=d['anchors'];E=graph(d)
    assert len({x,a,b})==3 and {x,a,b}<=V and edge(a,b) in E
    assert {t for t in V-{x} if edge(x,t) not in E}=={a,b}
    F=pairs(V)-E
    assert not any(pairs(T)<=F for T in I.combinations(V,3))
    assert matching(V-{x},F)==n-10
    w=d.get('word9')
    if w:word(w,E,n,9);assert w[x] in [w[a],w[b]]
    W=d.get('words',[])
    if isinstance(W,dict):W=list(W.values())
    if W:
        assert len(W)==2
        roots=set()
        for w in W:
            word(w,E,n,9)
            assert w[x] in [w[a],w[b]]
            roots.add(a if w[x]==w[a] else b)
        assert roots=={a,b}
    return E

def ring(d,src):
    V=set();E=set();X=[];A=tuple(d['anchors']);M=d['maps']
    assert len(M)==len(d['sources']) and len(M)>=3 and len(M)%2
    for m,k in zip(M,d['sources']):
        s=src[k];F=switch(s);S=set(m)
        assert len(m)==len(S)==s['n'] and set(A)<=S
        assert not V or V&S==set(A)
        assert {m[i] for i in s['anchors']}==set(A)
        V|=S;X.append(m[s['center']]);E|={edge(m[u],m[v]) for u,v in F}
    assert X==d['outputs'] and V==set(range(d['n']))
    E|={edge(X[i-1],x) for i,x in enumerate(X)}
    assert E==graph(d);word(d['word10'],E,d['n'],10)
    print('exact ten, odd ring:',d['n'],len(E),len(X))

def ore(d):
    old=set();E=set();A=[];X=[]
    assert len(d['source'])==len(d['maps'])==2
    for m,s in zip(d['maps'],d['source']):
        F=switch(s);U=set(m);assert len(U)==len(m)==s['n']
        if old:
            O=U&old;assert len(O)==3 and pairs(O)<=E and pairs(O)<={edge(m[u],m[v]) for u,v in F}
        old|=U;E|={edge(m[u],m[v]) for u,v in F}
        A.append({m[u] for u in s['anchors']});X.append(m[s['center']])
    assert len(set.union(*A,set(X)))==6 and not (set.union(*A,set(X))&O)
    assert tuple(d['bridge'])==edge(*X);E.add(edge(*X))
    choices=set(I.product(*A))
    for start,t,U,V,a,b in d['cells']:
        assert (a,b) in choices;choices.remove((a,b));assert 1<=t<=6
        assert set(U)<set(range(15)) and set(V)<set(range(15))
        S=set(range(start,start+15));assert not S&old;old|=S
        F=(pairs(range(8))-{(0,1)})|pairs(range(8,15))
        F|={(0,i) for i in range(8,8+t)}|{(1,i) for i in range(8+t,15)}
        # The cell is not seven-colourable: the two missing-edge ends of K8
        # must match; all seven right clique sites then exclude that hue.
        assert len(F)==55
        E|={(start+u,start+v) for u,v in F}
        E|={edge(start+v,X[0] if v in U else a) for v in range(15)}
        E|={edge(start+v,X[1] if v in V else b) for v in range(15)}
    assert not choices and old==set(range(d['n'])) and E==graph(d)
    word(d['word10'],E,d['n'],10)
    # In any nine-word a unique cell has all its taps in the two
    # different bridge-end hues; that cell would need a seven-word.
    print('exact ten, shared-triangle Ore:',d['n'],len(E))
def component(P,V,s):
    R={s};todo=[s]
    while todo:
        a=todo.pop()
        for b in V-R:
            if edge(a,b) in P:R.add(b);todo.append(b)
    return R
def sealed(P,n,x,a,b):
    C=component(P,set(range(n))-{a,b},x)-{x}
    return b in component(P-{edge(a,b)},C|{a,b},a)
def rotation_check(P,R,n):
    assert len(R)==n
    D={(u,v) for u,A in enumerate(R) for v in A}
    assert D=={a for u,v in P for a in [(u,v),(v,u)]}
    assert sum(map(len,R))==len(D)
    V=set(range(n))
    while V:
        C=component(P,V,min(V));V-=C
        if len(C)==1:continue
        f=0
        while any(u in C for u,v in D):
            t=next((u,v) for u,v in D if u in C);u,v=t;f+=1
            while (u,v) in D:
                D.remove((u,v));u,v=v,R[v][R[v].index(u)-1]
            assert (u,v)==t
        assert len(C)-sum(len(R[v]) for v in C)//2+f==2
def native(d):
    E=switch(d);P=[{tuple(z) for z in p}for p in d['pages']]
    assert len(P)==2 and P[0]|P[1]==E and not P[0]&P[1]
    for p,r in zip(P,d['rot']):rotation_check(p,r,d['n'])
    X=[sealed(p,d['n'],d.get('center',d.get('output')),*d['anchors']) for p in P]
    assert not ('sealed' in d) or X==d['sealed']
    print('native switch:',d['n'],len(E),list(map(len,P)),'sealed:',X)

if __name__=='__main__':
    a,b,*parts=sys.argv[1:]
    D=read(a);S=D['switches']
    for s in S.values():switch(s)
    for d in D['rings']:ring(d,S)
    for d in read(b):ore(d)
    for p in parts:native(read(p))
