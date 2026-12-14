"""Check the large examples directly from rotations, with no builder dependency."""
from collections import Counter
from itertools import combinations
import json
from verify import check_layers, wordcheck, norm, partitions

def components(vertices, rows):
    todo = set(vertices)
    while todo:
        stack = [todo.pop()]
        component = set()
        while stack:
            u = stack.pop()
            component.add(u)
            for v in rows[u]:
                if v in todo:
                    stack.append(v)
                    todo.remove(v)
        yield component

def planar_edges(n, rows):
    assert len(rows)==n
    for u,row in enumerate(rows):
        assert len(row)==len(set(row))
        assert all(type(v) is int and 0<=v<n and v!=u and u in rows[v] for v in row)
    assert len(list(components(range(n),rows)))==1
    darts = {(u,v) for u,row in enumerate(rows) for v in row}
    edges = {(u,v) for u,v in darts if u<v}
    faces = 0
    while darts:
        first = arc = next(iter(darts))
        while arc in darts:
            darts.remove(arc)
            a,b = arc
            arc = (b,rows[b][rows[b].index(a)-1])
        assert arc==first
        faces += 1
    assert n-len(edges)+faces==2
    return edges

def verify_example(record,profile,d):
    n = d['n']
    h,P,F = check_layers(record['block'])
    old = P[0]|P[1]
    assert len(d['rotation'])==2
    pages = [planar_edges(n,row) for row in d['rotation']]
    assert not pages[0]&pages[1]
    for i,A in enumerate(pages):
        assert {e for e in A if e[1]<h} == P[i]
    E = pages[0]|pages[1]
    deg = Counter(x for e in E for x in e)
    assert min(deg[i] for i in range(n))>=9
    assert min(deg[i] for i in range(h,n))>=11
    S = record['S']
    outgoing = Counter(u for u,v in E if u<h<=v)
    assert set(outgoing)==set(S) and min(outgoing.values())>=5
    assert sum(outgoing.values()) >= record['outgoing_edges']
    L = d['rotation'][record['layer']-1]
    pairs,triples = set(),set()
    for C in components(range(h,n),L):
        contacts = sorted({u for v in C for u in L[v] if u<h})
        assert len(contacts)<=3
        pairs.update(combinations(contacts,2))
        triples.update(combinations(contacts,3))
    assert sorted(pairs)==list(map(tuple,profile['pairs']))
    assert sorted(triples)==list(map(tuple,profile['triples']))
    wanted = {norm(w,S) for w in partitions(h,old)}
    for w in d['colours']:
        wordcheck(n,E,w,9)
    assert wanted=={norm(w,S) for w in d['colours']}
    return (n,len(E),len(wanted))

if __name__=='__main__':
    with open('contacts.json') as f:
        profiles = json.load(f)
    with open('bounds.json') as f:
        bounds = json.load(f)
    with open('realised.json') as f:
        examples = json.load(f)
    assert len(profiles)==len(bounds)==10
    sizes = []
    for pr,record in zip(profiles,bounds):
        assert all(pr[k]==record[k] for k in ['S','layer','block'])
        for profile in pr['minimal']:
            sizes.append(verify_example(record,profile,examples[len(sizes)]))
    assert len(sizes)==len(examples)==18
    print('Realised profiles verified',len(sizes), 'vertices',min(sizes)[0], 'through',max(sizes)[0])
    print('All terminal patterns extend, total witnesses',sum(x[2] for x in sizes))
    print('Every exterior degree is at least 11. Every terminal has at least five exterior neighbours.')
