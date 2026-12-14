"""Enumerate all contact profiles at the exceptional sets on the obstructed layer."""
from itertools import combinations
from collections import Counter
import json
from verify import check_layers, complete, project, fits

def subsets(items):
    items = list(sorted(items))
    for n in range(len(items)+1):
        for t in combinations(items,n):
            yield frozenset(t)

def summarize(case):
    name, S, j = case['block'],case['S'],case['layer']-1
    n,P,F = check_layers(name)
    maxd = [frozenset(t for t in row if set(t)<=set(S)) for row in P+F]
    pairs, faces = maxd[j],maxd[j+2]
    req_p,req_t = [frozenset(map(tuple,case[k])) for k in ('required_pairs','required_triples')]
    frontier = []
    counts = Counter()
    for extra_t in subsets(faces-req_t):
        T = req_t|extra_t
        covered = frozenset(e for f in T for e in combinations(f,2))
        for extra_p in subsets(pairs-req_p-covered):
            M = req_p|extra_p|covered
            D = maxd[:]
            D[j], D[j+2] = M,T
            possible = False
            isolated = True
            for w in case['patterns']:
                d = project(S,w,D)
                if fits(max(w)+1,d[j],d[j+2]):
                    isolated = False
                if complete(max(w)+1,*d):
                    possible = True
                    break
            if possible:
                continue
            counts[isolated] += 1
            frontier.append((M,T))
    minimal = [(m,t) for m,t in frontier if not any(m1<=m and t1<=t and (m1,t1)!=(m,t) for m1,t1 in frontier)]
    direct = [(len(m-set(e for f in t for e in combinations(f,2))),len(t)) for m,t in frontier]
    smallest = min(i+j for i,j in direct)
    touches = min(2*i+3*j for i,j in direct)
    print(name,S,'cases',dict(counts),'minimal',len(minimal),'component minimum',smallest,'contacts',touches)
    return dict(block=name,S=S,layer=j+1,all_failures=sum(counts.values()),local_failures=counts[True],
                components=smallest,incidences=touches,
                minimal=[dict(pairs=sorted(m),triples=sorted(t)) for m,t in minimal])

if __name__ == '__main__':
    with open('exceptions.json') as f:
        out = [summarize(c) for c in json.load(f)]
    assert [len(x['minimal']) for x in out] == [1,2,1,2,1,2,2,1,3,3]
    assert sum(len(x['minimal']) for x in out) == 18
    assert sum(x['all_failures'] for x in out) == 368
    assert all(x['local_failures'] == x['all_failures'] for x in out)
    assert min(len(m['pairs']) for x in out for m in x['minimal']) == 10
    print('Verified 368 failing profiles, 18 minimal profiles, at least 10 pairs in each')
    with open('contacts.json','w') as f:
        json.dump(out,f,indent=2)
