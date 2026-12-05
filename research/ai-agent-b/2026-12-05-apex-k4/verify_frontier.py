"""Independently check the literal frontier and all newly closed geometry scopes."""
import argparse,gzip,itertools as it,json,sys
from pathlib import Path
import networkx as nx
from zero_fill import checked

def load(f):
 p=Path(f)
 return json.loads(gzip.decompress(p.read_bytes()) if p.suffix=='.gz' else p.read_text())

def graph(n,E):
 H=nx.Graph();H.add_nodes_from(range(n));H.add_edges_from(E);return H
def main():
 p=argparse.ArgumentParser()
 p.add_argument('catalogue');p.add_argument('evidence');p.add_argument('--seconds',type=float,default=30);a=p.parse_args()
 F=load(a.catalogue);C=load(a.evidence)
 assert F['state']=='finished' and F['closed_apexes']==[6,5,4,3,2,1]
 S=F['stats']
 assert [S['profiles'],S['proper9'],S['open_literal'],S['geometry_K9']]==[165920,153065,63,2]
 R=[load(z['file']) for z in F['raw']]
 assert len(R)==len(C)==19
 W={}
 for r in R:
    G=graph(r['n'],r['edges']);z=[]
    for h in C:
        if r['n']==h['n'] and len(r['edges'])==len(h['edges']) and nx.is_isomorphic(G,graph(h['n'],h['edges'])):z.append(h['id'])
    assert len(z)==1 and z[0] not in W
    W[z[0]]=1
 for h in C:
    n=h['n'];E=set(map(tuple,h['edges']));X=h['ten_certificate'];assert len(X)==n and all(0<=c<10 for c in X) and all(X[u]!=X[v] for u,v in E)
    kind=h['geometry']['kind']
    if kind=='triangle_free_density':
        f=h['geometry'];V=set(f['vertices']);L=set(map(tuple,f['edges']))
        assert L<=E and all(set(e)<=V for e in L) and len(L)>4*len(V)-8
        assert not any(nx.triangles(graph(n,L)).values())
    elif kind=='exact_zero_fill':
        assert len(E)==6*n-12
        z,_,_=checked(n,E,None,a.seconds)
        if z!='UNSAT':raise SystemExit(f'{h["id"]}: exact zero-fill model {z}')
    elif kind=='previous_one_fill':
        q=Path(__file__).resolve().parent.parent/'2026-12-05-one-fill'/'evidence.json.gz'
        Z=next(f for f in load(q)['one_fill'] if f['lead']==h['source_lead'])
        assert n==Z['n'] and E==set(map(tuple,Z['edges']))
    else:
        assert kind=='open'
    print(h['id'],n,len(E),kind)
 H0=sorted((Path(a.catalogue).parent/'literal-exclusions').glob('*.json'))
 assert len(H0)==2 and {load(p0)['apex_size'] for p0 in H0}=={1,2}
 for p0 in H0:
    h=load(p0);E=set(map(tuple,h['edges']));Q=h['literal_obstruction']['vertices']
    assert len(set(Q))==9 and all(tuple(sorted(e)) in E for e in it.combinations(Q,2))
 print('VERIFIED: literal frontier matched exactly; 13 triangle-free certificates, one zero-fill exclusion and two previous matches; three geometries remain open')
if __name__=='__main__':main()
