"""Exact saturated biplanarity using two triangular surface encodings."""
import json,gzip,sys,time,itertools as I
from pathlib import Path
from pysat.solvers import Cadical195
from pysat.card import CardEnc
import networkx as nx
ROOT=Path(__file__).parent
sys.path.insert(0,str(ROOT.parent))
from replay import native, sealed, graph
def e(a,b):return tuple(sorted((a,b)))
def setup(d):
    n=d['n'];V=set(range(n));E=graph(d)
    assert len(E)==6*n-12
    idx={z:i+1 for i,z in enumerate(sorted(E))};v=len(idx);C=[]
    ts=[t for t in I.combinations(range(n),3)if all(z in E for z in I.combinations(t,2))]
    T=[{},{}]
    def card(L,b,atleast=False,pre=None):
        nonlocal v
        if len(L)<b and atleast:
            C.append([pre]if pre else []);return
        f=(CardEnc.atleast if atleast else CardEnc.atmost)(L,b,top_id=v)
        v=max(v,f.nv);C.extend(([pre,*q]if pre else q) for q in f.clauses)
    C.append([1])  # swap pages.
    for h in (0,1):
        sign=1-2*h
        own=lambda z: sign*idx[z]
        for t in ts:
            v+=1;T[h][t]=v
            C.extend([[-v,own(z)]for z in I.combinations(t,2)])
        card([own(z)for z in idx],3*n-6)
        for z in idx:
            L=[j for t,j in T[h].items()if set(z)<=set(t)]
            card(L,2,pre=-own(z));card(L,2,True,pre=-own(z))
        for u in V:
            q=[own(z)for z in idx if u in z]
            card(q,3,True)
    return C,idx,T

def iterate(d,secs,prefix):
    V=set(range(d['n']));C,idx,T=setup(d);used=[];end=time.monotonic()+secs
    with Cadical195(bootstrap_with=C,with_proof=True) as sat:
        while time.monotonic()<end:
            sat.conf_budget(22000);a=sat.solve_limited()
            if a is None:continue
            if not a:
                proof=sat.get_proof() or []
                if not proof or proof[-1].strip()!='0':proof.append('0')
                U=C+[c for _,c in used];mv=max(abs(x)for c in U for x in c)
                for ext,body in [('cnf',f'p cnf {mv} {len(U)}\n'+'\n'.join(' '.join(map(str,c))+' 0'for c in U)+'\n'),('drat','\n'.join(proof)+'\n')]:
                    with gzip.open(str(prefix)+'.'+ext+'.gz','wt') as f:f.write(body)
                Path(str(prefix)+'.cuts.json').write_text(json.dumps(used,separators=(',',':'))+'\n')
                print('UNSAT',len(used),flush=True);return
            m=set(sat.get_model());P=[[z for z,i in idx.items()if (i in m)==(h==0)]for h in (0,1)]
            bad=False
            for h in (0,1):
                A=nx.Graph();A.add_nodes_from(V);A.add_edges_from(P[h])
                def add(w,c):
                    nonlocal bad
                    used.append((w,c));sat.add_clause(c);bad=True
                comps=list(nx.connected_components(A))
                if len(comps)>1:
                    for U in comps:
                        add(['component',h,sorted(U)],[(1-2*h)*i for(u,v),i in idx.items()if (u in U)!=(v in U)])
                    continue
                F=[t for t,j in T[h].items()if j in m]
                for u in sorted(V):
                    L=nx.Graph();L.add_nodes_from(A[u])
                    L.add_edges_from(tuple(v for v in t if v!=u) for t in F if u in t)
                    comp=list(nx.connected_components(L))
                    if len(comp)<2:continue
                    for B in comp:
                        z=min(set(A[u])-B);R=[t for t in F if u in t and set(t)-{u}<=B]
                        assert len(R)==len(B) and len(B)>=3 and all(L.degree(v)==2 for v in B)
                        add(['cycle',h,u,z,R],[-T[h][t] for t in R]+[-(1-2*h)*idx[e(u,z)]])
            if bad:continue
            R=[]
            for a in P:
                G=nx.Graph(a);G.add_nodes_from(V)
                ok,r=nx.check_planarity(G);assert ok
                R.append([list(r.neighbors_cw_order(v)) for v in sorted(V)])
            x=d['center'];p,q=d['anchors']
            d.update(pages=P,rot=R,pages_complete=True,geometry='VERIFIED',sealed=[sealed(set(a),d['n'],x,p,q)for a in P])
            native(d)
            Path(str(prefix)+'.split.json').write_text(json.dumps(d,separators=(',',':'))+'\n')
            print('SAT',len(used),flush=True);return
    print('UNKNOWN',len(used),flush=True)
if __name__=='__main__':
    d=json.loads(Path(sys.argv[1]).read_text())
    iterate(d,float(sys.argv[2]),Path(sys.argv[3]))
