"""Exact unoriented facial-boundary test on a single (unembedded) planar page."""
import argparse
import itertools
import json
from pathlib import Path
import networkx as nx

def query(page, cycle):
    cycle = tuple(cycle)
    if len(cycle) < 3 or len(cycle) != len(set(cycle)):
        raise ValueError('cycle is not simple')
    if not all(page.has_edge(u,v) for u,v in zip(cycle,cycle[1:]+cycle[:1])):
        raise ValueError('cycle includes an absent boundary edge')
    wheel = page.copy()
    hub = object()
    wheel.add_edges_from((hub,v) for v in cycle)
    return nx.check_planarity(wheel)[0]

def canon(C):
    C = tuple(C)
    i = C.index(min(C))
    A = C[i:]+C[:i]
    return min(A, A[:1]+A[1:][::-1])

def self_test():
    def cycles(g):
        for k in range(3,len(g)+1):
            for D in itertools.combinations(g,k):
                a,*B = sorted(D)
                for P in itertools.permutations(B):
                    if P[0]>P[-1]: continue
                    A = (a,)+P
                    if all(g.has_edge(u,v) for u,v in zip(A,A[1:]+A[:1])):yield A
    def facial(g):
        total = len(g)-g.number_of_edges()
        opt = []
        for v in g:
            A = sorted(g[v])
            opt.append([tuple(A)] if len(A)<3 else [(A[0],)+z for z in itertools.permutations(A[1:])])
        out = set()
        for r in itertools.product(*opt):
            rot = dict(zip(g,r))
            order = {(v,u):P[(i+1)%len(P)] for v,P in rot.items() for i,u in enumerate(P)}
            D=set(order)
            fs=[]
            while D:
                p=min(D);q=p;face=[]
                while q in D:
                    v,u=q;face.append(v);D.remove(q);q=u,order[u,v]
                assert p==q
                fs.append(face)
            if total+len(fs)!=2:continue
            out.update(canon(C) for C in fs if len(C)>=3 and len(set(C))==len(C))
        return out
    graphs=tests=valid=0
    for g in nx.graph_atlas_g():
        if len(g) < 3 or len(g)>6 or not nx.is_connected(g) or g.number_of_edges()<len(g):continue
        if not nx.check_planarity(g)[0]: continue
        graphs+=1
        fs=facial(g)
        for c in cycles(g):
            actual=query(g,c);tests+=1;valid+=int(actual)
            assert actual==(c in fs),(list(g.edges()),c)
    print(f'{tests} simple cycles across {graphs} planar graphs; {valid} facial.')
    
if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('target',type=Path,nargs='?')
    a.add_argument('--page',type=int,choices=(0,1),default=0)
    a.add_argument('--cycle',nargs='+',type=int)
    a.add_argument('--self-test',action='store_true')
    args=a.parse_args()
    if args.self_test:self_test()
    else:
        if args.target is None or args.cycle is None:a.error('provide a target and --cycle, or --self-test')
        j=json.loads(args.target.read_text()); G=nx.Graph();G.add_nodes_from(range(j['n']));G.add_edges_from(j['pages'][args.page])
        print('FACIAL' if query(G,args.cycle) else 'NOT FACIAL')
