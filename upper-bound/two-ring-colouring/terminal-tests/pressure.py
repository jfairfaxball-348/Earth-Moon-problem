"""Boundary incidence bounds from smaller projected graphs and low-degree deletion."""
from verify import check_layers, complete, project
from contacts import subsets
import json
from itertools import combinations,product
from functools import lru_cache

def role_choices(case,contact):
    S = case['S']
    rules=[]
    for w in case['patterns']:
        r = max(w)+1
        options=[]
        for retained in subsets(range(r)):
            V = [v for i,v in enumerate(S) if w[i] in retained]
            D = [frozenset(t for t in row if set(t)<=set(V)) for row in contact]
            colours = [sorted(retained).index(w[S.index(v)]) for v in V]
            if complete(len(retained),*project(V,colours,D)):
                continue
            assert len(retained) in (5,6)
            options.append(tuple((tuple(i for i,c in enumerate(w) if c==j),10-len(retained)) for j in sorted(retained)))
        assert options
        rules.append(options)
    return list(product(*rules))

@lru_cache(None)
def minsum(base,demands):
    for ix,needed in demands:
        if sum(base[i] for i in ix)<needed:
            return min(minsum(base[:i]+(base[i]+1,)+base[i+1:],demands) for i in ix)
    return sum(base)

def profile_minimum(case):
    S = case['S']
    n,P,F = check_layers(case['block'])
    j = case['layer']-1
    maxd = [frozenset(t for t in row if set(t)<=set(S)) for row in P+F]
    pairs, faces = maxd[j],maxd[j+2]
    req_p,req_t = [frozenset(map(tuple,case[k])) for k in ('required_pairs','required_triples')]
    best = [1000]*5
    for extra_t in subsets(faces-req_t):
        T = req_t|extra_t
        covered = frozenset(e for f in T for e in combinations(f,2))
        for extra_p in subsets(pairs-req_p-covered):
            M = req_p|extra_p|covered
            D = maxd[:]
            D[j], D[j+2] = M,T
            if any(complete(max(w)+1,*project(S,w,D)) for w in case['patterns']):
                continue
            roles = role_choices(case,D)
            base = tuple(sum(v in e for e in (M-covered)|T) for v in S)
            a = min(minsum(base,tuple(sorted(set(e for option in opt for e in option),key=lambda e:(len(e[0]),e)))) for opt in roles)
            u = len(M-covered)
            cost = a+2*u
            best = [min(x,y) for x,y in zip(best,[a,u,cost,(cost+2)//3,len(T)+u])]
    print(case['block'],S,'outgoing edges, uncovered pairs, weighted cost, vertices, components',best)
    return best

if __name__=='__main__':
    with open('exceptions.json') as f:
        cases = json.load(f)
    with open('contacts.json') as f:
        contacts = json.load(f)
    expected = [(6,29,11), (6,28,10), (6,29,11), (8,26,12), (7,28,12),
                (6,28,10), (8,26,12), (7,28,12), (6,28,11), (6,28,11)]
    assert len(cases) == len(contacts) == len(expected)
    table = []
    for case,c,row in zip(cases,contacts,expected):
        a,u,cost,p,b = profile_minimum(case)
        assert (b,a,p) == row and c['S']==case['S'] and c['components']==b
        table.append(dict(block=c['block'], S=c['S'], layer=c['layer'], minimal=len(c['minimal']),
                          components=b, outgoing_edges=a, exterior_vertices=p))
    with open('bounds.json','w') as f:
        json.dump(table,f,indent=2)
