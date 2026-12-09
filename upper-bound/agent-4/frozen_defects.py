#!/usr/bin/env python3
"""Reproduce the isolated-low quotient obstruction (NetworkX)."""
import argparse
import hashlib
import json
import random
from collections import Counter
from itertools import combinations
import networkx as nx

def triangulation(level):
    g = nx.icosahedral_graph()
    faces = [t for t in combinations(range(12), 3)
             if all(g.has_edge(a,b) for a,b in combinations(t,2))]
    assert len(faces)==20
    n=12
    for _ in range(level):
        mid,new={},[]
        for a,b,c in faces:
            ids=[]
            for x,y in [(a,b),(b,c),(c,a)]:
                key=tuple(sorted((x,y)))
                if key not in mid:
                    mid[key]=n
                    n+=1
                ids.append(mid[key])
            x,y,z=ids
            new.extend([(a,x,z),(b,y,x),(c,z,y),(x,y,z)])
        faces=new
    g=nx.Graph()
    g.add_nodes_from(range(n))
    g.add_edges_from(e for f in faces for e in combinations(f,2))
    adj=[set(g[v]) for v in range(n)]
    assert n==10*4**level+2 and g.number_of_edges()==3*n-6
    assert [v for v in range(n) if len(adj[v])==5]==list(range(12))
    assert all(len(a) in (5,6) for a in adj)
    assert nx.check_planarity(g)[0]
    assert all(len(adj[x]&adj[y])==2 for x,y in g.edges())
    for v in range(n):
        for x,y in combinations(sorted(adj[v]),2):
            if y not in adj[x]:
                assert all(b in adj[a] for a,b in combinations(adj[x]&adj[y],2))
    return adj

def balls(adj,radius):
    result=[]
    for v in range(len(adj)):
        seen,front={v},{v}
        for _ in range(radius):
            front=set().union(*(adj[w] for w in front))-seen
            seen|=front
        result.append(seen)
    return result

def build(level,seed):
    adj=triangulation(level)
    n=len(adj)
    rng=random.Random(seed)
    b3,b5=balls(adj,3),balls(adj,5)
    p=[s-{v} for v,s in enumerate(b3)]
    order=list(range(n)); rng.shuffle(order)
    centers=list(range(12))
    assert all(y not in b5[x] for x,y in combinations(centers,2))
    blocked=set().union(*(b5[v] for v in centers))
    for v in order:
        if v not in blocked:
            centers.append(v); blocked|=b5[v]
            if len(centers)==24: break
    assert len(centers)==24
    fixed={}
    for i in range(12):
        a,b=centers[i],centers[i+12]
        fixed[a],fixed[b]=b,a
    star=[w for v in centers for w in sorted(adj[v])]
    assert len(star)==len(set(star))==132
    remote=[]
    for v in order:
        if v not in blocked:
            remote.append(v); blocked|=b3[v]
            if len(remote)==len(star): break
    assert len(remote)==len(star)
    for a,b in zip(star,remote):
        fixed[a],fixed[b]=b,a
    assert len(fixed)==288 and len(set(fixed.values()))==len(fixed)
    forbidden=set().union(*(adj[v] for v in remote))
    assert not (forbidden & fixed.keys())
    assert all(fixed[v] not in p[fixed[w]] for v in fixed for w in p[v] if w in fixed)
    free=[v for v in range(n) if v not in fixed]
    image=[-1]*n
    for v,w in fixed.items(): image[v]=w
    targets=free[:]; rng.shuffle(targets)
    for v,w in zip(free,targets): image[v]=w
    inv=[-1]*n
    for v,w in enumerate(image): inv[w]=v
    def conflict(v):
        return (v in forbidden and image[v] in forbidden) or any(image[w] in p[image[v]] for w in p[v])
    def good_swap(u,w):
        a,b=image[u],image[w]
        return (w!=u and w not in p[u]
                and not (u in forbidden and b in forbidden)
                and not (w in forbidden and a in forbidden)
                and all(image[z] not in p[b] for z in p[u])
                and all(image[z] not in p[a] for z in p[w]))
    swaps=0
    for u in free:
        if not conflict(u): continue
        candidates=free[:]; rng.shuffle(candidates)
        w=next(w for w in candidates if good_swap(u,w))
        a,b=image[u],image[w]
        image[u],image[w]=b,a; inv[a],inv[b]=w,u
        swaps+=1
    assert not any(conflict(v) for v in range(n))
    q=[{inv[w] for w in adj[image[v]]} for v in range(n)]
    assert all(not adj[v]&q[v] for v in range(n))
    union=[adj[v]|q[v] for v in range(n)]
    low=[v for v in range(n) if len(union[v])==11]
    assert set(low)==set(centers)
    assert all(len(union[v])==(11 if v in low else 12) for v in range(n))
    assert all(not (union[v]&set(low)) for v in low)
    assert all(len(neighbors&set(low))<=1 for neighbors in union)
    common_counts=Counter(tuple(sorted((x,y))) for v in range(n)
                          for x,y in combinations(union[v],2) if y not in union[x])
    assert max(common_counts.values())<=4
    pair_tests=nonedges=zero_common=one_common=0
    for v in low:
        for x,y in combinations(sorted(union[v]),2):
            pair_tests+=1
            if y in union[x]: continue
            nonedges+=1
            common=(union[x]&union[y])-{v}
            assert common<=union[v] and len(common)<=1
            if common:
                one_common+=1
                opposite=q[v] if x in adj[v] else adj[v]
                assert not (opposite&(union[x]|union[y]))
                assert all(len(union[a]&union[b])==2
                           for a,b in combinations(opposite,2) if b in union[a])
                assert any(b in union[a] for a,b in combinations(opposite,2))
            else:
                zero_common+=1
            assert y not in b3[x] or image[y] not in b3[image[x]]
            assert not ((adj[x]&q[y])|(q[x]&adj[y]))-{v}
    g=nx.Graph(); g.add_nodes_from(range(n))
    g.add_edges_from((v,w) for v in range(n) for w in union[v] if v<w)
    colors=nx.coloring.greedy_color(g,strategy='smallest_last')
    assert all(colors[v]!=colors[w] for v,w in g.edges())
    assert max(colors.values())+1<=11
    return {'level':level,'seed':seed,'vertices':n,'edges_per_page':3*n-6,
            'degree11_vertices':len(low),'degree12_vertices':n-len(low),
            'low_neighbor_pairs':pair_tests,'nonadjacent_low_neighbor_pairs':nonedges,
            'max_low_neighbors_of_any_vertex':max(len(a&set(low)) for a in union),
            'zero_common_after_deletion':zero_common,'one_common_after_deletion':one_common,
            'global_nonedge_common_max':max(common_counts.values()),
            'swaps':swaps,'colors':max(colors.values())+1,
            'permutation_sha256':hashlib.sha256(json.dumps(image,separators=(',',':')).encode()).hexdigest()}

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--level',type=int,default=5)
    parser.add_argument('--seed',type=int,default=20261209)
    args=parser.parse_args()
    print(json.dumps(build(args.level,args.seed),indent=2))
