"""Stdlib checker for fixed-rotation chord envelopes, without a SAT solver."""
import argparse
import collections
import gzip
import itertools as it
import json
from functools import lru_cache
from pathlib import Path

def edge(x,y):return tuple(sorted((x,y)))

def verify_page(n,E,faces):
    A={u:set() for u in range(n)}
    for u,v in E:
        assert 0<=u<v<n
        A[u].add(v);A[v].add(u)
    used=set();turn=collections.defaultdict(dict);FC=collections.Counter()
    for F in faces:
        assert len(F)>=2 and all(0<=u<n for u in F)
        for a,u,v in zip(F[-1:]+F[:-1],F,F[1:]+F[:1]):
            assert v in A[u] and (u,v) not in used and a not in turn[u]
            used.add((u,v));turn[u][a]=v
        FC[F[0]]+=1
    if len(used)!=2*len(E):return False  # Some nonsimple walks were omitted.
    for u,L in A.items():
        if not L:continue
        d=turn[u]
        assert set(d)==set(d.values())==L
        sub=set();v=min(L)
        while v not in sub:sub.add(v);v=d[v]
        assert v==min(L) and sub==L
    free=set(range(n))
    while free:
        v=min(free);S={v};stack=[v]
        while stack:
            for w in A[stack.pop()]-S:
                S.add(w);stack.append(w)
        free-=S
        m=sum(len(A[x]) for x in S)//2
        f=sum(FC[x] for x in S)
        if len(S)==1:assert (m,f)==(0,0)
        else:assert len(S)-m+f==2
    return True

def check(z,strict=True):
    n=z['n'];P=[set(map(tuple,A)) for A in z['base']];F=z['face_rosters'];E=P[0]|P[1]
    assert not P[0]&P[1] and len(E)==z['size']
    full=z.get('full_face_walks',F)
    def canonical(A):
        t=tuple(A)
        return min(t[i:]+t[:i] for i in range(len(t)))
    assert all(set(map(canonical,A))<=set(map(canonical,B)) for A,B in zip(F,full))
    if not all(verify_page(n,A,B) for A,B in zip(P,full)):
        if strict:raise AssertionError('missing facial walks')
        return None
    V=[];pairs=collections.defaultdict(list);blocked=[]
    def create(e):
        k=len(V);V.append(e);pairs[e].append(k);blocked.append(0);return k
    def conflict(a,b):
        blocked[a]|=1<<b;blocked[b]|=1<<a
    for page in F:
        for R in page:
            L={}
            for a,b in it.combinations(range(len(R)),2):
                e=edge(R[a],R[b])
                if e not in E:L[a,b]=create(e)
            for ((a,b),x),((c,d),y) in it.combinations(L.items(),2):
                if a<c<b<d or c<a<d<b:conflict(x,y)
    for Q in pairs.values():
        for x,y in it.combinations(Q,2):conflict(x,y)
    K=[]
    for c in z['palettes']:
        assert len(c)==n and all(0<=u<9 for u in c) and all(c[u]!=c[v] for u,v in E)
        K.append(sum(1<<i for i,(u,v) in enumerate(V) if c[u]==c[v]))
    assert K
    @lru_cache(None)
    def dfs(b,U):
        if not U:return True
        S=min((u&~b for u in U),key=int.bit_count)
        while S:
            x=S&-S;S^=x
            if dfs(b|blocked[x.bit_length()-1],tuple(u for u in U if not u&x)):return True
        return False
    assert not dfs(0,tuple(sorted(set(K))))
    return len(V),len(K),dfs.cache_info().currsize

def main():
    p=argparse.ArgumentParser();p.add_argument('archive',nargs='?',default=str(Path(__file__).with_name('rosters.json.gz')),type=Path);a=p.parse_args()
    W=json.loads(gzip.decompress(a.archive.read_bytes()))
    assert len(W)>=1
    h=[check(z) for z in W]
    print('verified',len(h),'exact envelopes;',sum(t[0] for t in h),'placements and',sum(t[1] for t in h),'palettes')
if __name__=='__main__':main()
