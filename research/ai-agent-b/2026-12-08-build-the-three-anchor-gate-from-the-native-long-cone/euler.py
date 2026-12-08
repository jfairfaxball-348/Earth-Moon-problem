"""Exact separator DP for max |E(S)|-6|S| over |S|>=3, with a witness."""
from functools import lru_cache
from itertools import combinations
import json
import sys
import time
from pathlib import Path


def e(u,v):return tuple(sorted((u,v)))


def best_score(F,bags,parent):
    children=[[]for _ in bags]
    for k,j in enumerate(parent):
        if j>=0:children[j].append(k)
    own_v=[set()for _ in bags]
    own_e=[set()for _ in bags]
    loc={}
    for k,W in enumerate(bags):
        for v in W:loc.setdefault(v,[]).append(k)
    for v,i in loc.items():
        A=set(i)
        assert sum(parent[j] not in A for j in A)==1
        own_v[min(i)].add(v)
    for u,v in F:
        i=sorted(set(loc[u])&set(loc[v]))
        assert i
        own_e[i[0]].add((u,v))
    sep=[bags[k] & bags[v]if v>=0 else set()for k,v in enumerate(parent)]
    def states(V):
        V=sorted(V)
        for k in range(len(V)+1):
            yield from map(frozenset,combinations(V,k))
    @lru_cache(None)
    def table(k,SE):
        best={}
        for X in states(bags[k]-sep[k]):
            A=set(SE|X)
            s=len(A&own_v[k])
            f=sum(u in A and v in A for u,v in own_e[k])-6*s
            t={min(s,3):(f,set(A&own_v[k]))}
            for j in children[k]:
                next0={}
                for m,(w,U)in t.items():
                    for l,(v,V)in table(j,frozenset(A&sep[j])).items():
                        h=min(m+l,3);z=w+v
                        if h not in next0 or z>next0[h][0]:next0[h]=(z,U|V)
                t=next0
            for j,(s,V)in t.items():
                if j not in best or s>best[j][0]:best[j]=(s,V)
        return best
    s,V=table(0,frozenset())[3]
    assert len(V)>=3 and sum(u in V and v in V for u,v in F)-6*len(V)==s
    return s,V


def rail_score(D,Q):
    F={tuple(f)for f in Q['edges']};p,q=Q['probes']
    rails=set(Q['rails'][0]+Q['rails'][1]);B=[{p,q}|rails];par=[-1]
    for sub in Q['bodies']:
        M=dict(enumerate(sub['vertices']));prev=0
        for block in D['blocks']:
            S={M[u]for f in block['edges'] for u in f}|{p,q}
            B.append(S)
            par.append(prev)
            prev=len(B)-1
    v,H=best_score(F,B,par)
    return dict(n=Q['n'],m=len(F),best_score=v,violation=v>-12,
                maximizer=sorted(H),maximizer_edges=sum(u in H and w in H for u,w in F))


def main():
    a=Path(sys.argv[1])
    d=json.loads(a.read_text());r=rail_score(d['donor'],d.get('rail_exact_target',d.get('rail_target')))
    print(json.dumps(r))


if __name__=='__main__':
    main()
