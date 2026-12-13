#!/usr/bin/env python3
"""Check exact ordinary colour-class coexistence and reserved-edge graphs."""
from pathlib import Path
from itertools import combinations
from functools import lru_cache
from base64 import b85decode
from gzip import decompress
import json
from controls import geom,word
from rotation import edge,edges
P=Path(__file__).resolve().parent
def bits(S):
    while S:
        bit=S&-S;S-=bit
        yield bit.bit_length()-1

def atlas(d):
    g=d['source'];E=geom(g);word(g,E,9)
    n=g['n'];W=g['weight'];c=g['cap']
    assert len(W)==n and all(isinstance(x,int)and x>0 for x in W)and sum(W)==9*c
    A=[0]*n
    for u,v in E:A[u]|=1<<v;A[v]|=1<<u
    C=set()
    def stable(S,T,z):
        assert z<=c
        if z==c:C.add(T)
        for i in bits(S):
            b=1<<i;S-=b
            stable(S&~A[i],T|b,z+W[i])
    H=(1<<n)-1
    stable(H,0,0)
    L=d['class_masks'];assert L==sorted(C)
    for s in L:
        w=list(map(int,d['single_word'][str(s)]))
        assert s==sum(1<<i for i,x in enumerate(w)if x==8)
        assert len(w)==n and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in E)
    V=[tuple(s for s in L if s>>u&1)for u in range(n)]
    @lru_cache(None)
    def tiled(S):
        if not S:return True
        # A canonical lowest-index pivot is intentionally different
        # from the generation heuristic of a scarce-class pivot.
        q=(S&-S).bit_length()-1
        excludes=H^S
        return any(not t&excludes and tiled(S^t)for t in V[q])
    R=[0]*len(L);k0=0
    for i,j in combinations(range(len(L)),2):
        a,b=L[i],L[j]
        if not a&b and tiled(H^a^b):
            R[i]|=1<<j;R[j]|=1<<i;k0+=1
    assert R==[int(v,16)for v in d['compatible']]
    print(n,len(E),len(L),'ordinary classes;',k0,'exact unordered coexistences')
    return E,L,R

def heads(g,a,expect_control):
    E,L,R=a;n=g['source']['n'];N=n+2
    H=(n,n+1);assert g['n']==N and tuple(g['reserved_edge'])==H
    P0,P1=(set(W)for W in g['contacts'])
    T=edges(g['edges'],N)
    assert T==E|{H}|{edge(u,n+h)for h,X in enumerate((P0,P1))for u in X}
    Z=[sum(1<<i for i,s in enumerate(L)if not s&sum(1<<u for u in W))for W in (P0,P1)]
    k=sum((R[i]&Z[1]).bit_count()for i in bits(Z[0]))
    assert Z[0]&Z[1]
    p=g['pre_word9'];assert len(p)==N and set(p)==set(range(9))
    assert p[n]==p[n+1] and all(p[u]!=p[v]for u,v in T-{H})
    if expect_control:
        assert T==geom(g);word(g,T,9);assert k==g['supported_unequal']>0
        print('Native reserved comparison control',N,len(T),'unequal coexisting ordered pairs',k)
    else:
        assert not k
        word(g,T,10)
        u,v=g['single_triangle_edge'];w=g['only_common_neighbour']
        assert (u,v)in T and {z for z in range(N)if z not in (u,v)and edge(u,z)in T and edge(v,z)in T}=={w}
        assert len(T)==6*N-12 and N>3
        # A split at this size has two spanning planar triangulations.
        # Every edge of either must have two distinct actual triangular
        # faces. This particular retained edge cannot.
        print('Exact ten, nonbiplanar at literal one-triangle edge',N,len(T),(u,v),w)

if __name__=='__main__':
    d=json.loads(decompress(b85decode(''.join((P/'atlas.b85').read_text().split()))))
    r={v['source']['n']:atlas(v)for v in d['atlases']}
    for g in d['native']:heads(g,r[g['source']['n']],True)
    for g in d['sealed']:heads(g,r[g['source']['n']],False)
