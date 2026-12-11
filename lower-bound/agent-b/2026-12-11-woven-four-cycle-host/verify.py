#!/usr/bin/env python3
"""Replay actual host partitions and the independent 41-vertex obstruction."""
import argparse, gzip, importlib, itertools as I, json, sys, tempfile
from pathlib import Path
import networkx as nx
P=Path(__file__).resolve().parent

def read(p):
    return json.loads((P/p).read_text())

def check_hosts():
    V=set(range(10));C={(0,1),(1,2),(2,3),(0,3)}
    F=set(I.combinations(sorted(V),2))-C
    for case in read('hosts.json'):
        assert {tuple(e)for e in case['missing']}==C
        H=[];pages=[]
        for p in case['pages']:
            A={tuple(e) for e in p}
            g=nx.Graph()
            g.add_nodes_from(V);g.add_edges_from(p)
            assert len(A)==len(p) and nx.check_planarity(g)[0]
            H.append(g);pages.append(A)
        assert len(pages)==2 and not (pages[0]&pages[1]) and set.union(*pages)==F
        reserve=[]
        for (u,v),(j,S)in zip(case['missing'],case['separators'],strict=True):
            r=set(S)
            assert r<=set(range(4,10)) and len(r)==len(S)
            assert not nx.has_path(H[j].subgraph(V-r),u,v)
            reserve.append(len(r))
        # For each new, separately tucked wire, the minimum deficit it costs is
        # [e(U)+(u-t)-binom(t,2)] - 6(u-t) = e(U)-5u+5t-binom(t,2).
        spend=sum(50-5*11+5*t-t*(t-1)//2 for t in reserve)
        print('Verified host layers',list(map(len,pages)), 'overlap sizes',reserve,
              'standalone compact wiring Euler spend',spend,'of',48-len(F))

def check_source(tools,drat):
    sys.path.insert(0,str(Path(tools).resolve()))
    cert=importlib.import_module('earth_moon_certificate')
    z=json.loads(gzip.decompress((P/'woven-41-226-proof.json.gz').read_bytes()))
    d=read('woven-41-226.json')
    F={tuple(e)for e in d['edges']};assert len(F)==226 and d['n']==41
    w=d['word10'];assert len(w)==41 and len(set(w))==10 and all(w[u]!=w[v]for u,v in F)
    U=d['tips'];C=d['core']
    assert len(set(C))==7 and len(set(U))==3 and not (set(U)&set(C))
    assert set(I.combinations(sorted(C),2))|{tuple(sorted((u,c)))for u,c in I.product(U,C)}<=F
    assert {tuple(sorted((u,v))) for u,v,_,_ in d['groups']}==set(I.combinations(sorted(U),2))
    for u,v,B,_ in d['groups']:
        assert len(set(B))==11
        H=nx.Graph();H.add_nodes_from(B);H.add_edges_from((a,b)for a,b in F if a in B and b in B)
        R=set(B)-{x for x in B if H.degree(x)==10}
        assert len(R)==5 and nx.is_connected(H.subgraph(R)) and all(k==2 for _,k in H.subgraph(R).degree())
        assert all(tuple(sorted((u,a))) in F or tuple(sorted((v,a))) in F for a in B)
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp)
        (p/'graph.json').write_text(json.dumps(z['graph.json']))
        (p/'obstructions.json').write_text(json.dumps(z['obstructions.json']))
        (p/'nonbiplanar.drat').write_text(z['nonbiplanar.drat'])
        n,edges,_=cert.read_graph(p/'graph.json')
        assert n==41 and set(edges)==F
        ob=[cert.validate_obstruction(n,edges,r,set(edges))for r in z['obstructions.json']]
        nv,rows=cert.partition_formula(n,edges,ob)
        (p/'nonbiplanar.cnf').write_bytes(b''.join(cert.dimacs_lines(nv,rows)))
        result=cert.replay(p,cert.find_checker(drat),None)
        assert result['proofs']['nonbiplanar']['status']=='VERIFIED'
        assert result['proofs']['nonbiplanar']['cnf_sha256']=='56527bdf8846be11cd2280218c3a9afe848f8659fa43eacc69aff32f2fdb12fe'
        assert result['proofs']['nonbiplanar']['proof_sha256']=='da32bc0cefc2c2f3b2d1cd2f8ac5aac46247584e120d7164526a4f394391dafc'
        print('Verified 41/226 exact-ten nonbiplanar closure; obstruction counts',result['obstruction_counts'])

if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('--tools',default='tools')
    a.add_argument('--drat-trim',default='drat-trim')
    a.add_argument('--host-only',action='store_true')
    args=a.parse_args()
    check_hosts()
    if not args.host_only:check_source(args.tools,args.drat_trim)
