"""Draw both sheets with a chosen terminal isolated on page zero."""
import itertools as I,time,sys,random,json
from pathlib import Path
from pysat.solvers import Cadical195
from pysat.card import CardEnc
import networkx as nx
from fast_planarity import check
from replay import graph,edge,pairs,native,sealed,switch
D=Path('B-switch-rings')
def draw(d,z, seconds, ghost=False):
    n=d['n'];V=set(range(n));E=graph(d)
    x=d['center'];a,b=d['anchors'];guard=edge(a,b);idx={e:i+1 for i,e in enumerate(sorted(E))}
    forced={v for v in E if z in v}
    if ghost:forced.add(guard)
    star=sorted(forced);choices=sorted(E-forced)
    U=set(V)-{z}
    A=CardEnc.atmost([idx[e] for e in choices],bound=3*len(U)-6,top_id=len(idx))
    B=CardEnc.atmost([-idx[e] for e in choices],bound=3*n-6-len(star),top_id=A.nv)
    with Cadical195(bootstrap_with=A.clauses+B.clauses+[[idx[e]] for e in star]) as S:
        # Keep both fixed stars and all real edges. Seed small necessary local constraints.
        for T in I.combinations(range(n),5):
            H=pairs(T)
            if not H<=E:continue
            if not H&forced:S.add_clause([idx[e] for e in H])
            S.add_clause([-idx[e] for e in H if e not in forced])
        t=time.monotonic()+seconds;C=0
        while time.monotonic()<t:
            S.conf_budget(4500);res=S.solve_limited()
            if res is None:continue
            if not res:return 'restricted-unsat',C,None
            m=set(S.get_model());P=[{e for e in E if idx[e] not in m},{e for e in E if idx[e] in m}]
            ok=True
            for h,H in enumerate(P):
                G=H|{guard} if ghost else H
                p,K=check(V,G,witness=True)
                if p:continue
                ok=False;C+=1
                S.add_clause([(-1 if h else 1)*idx[edge(*e)] for e in K if not (ghost and edge(*e)==guard) and not (h and edge(*e) in forced)])
            if ok:
                R=[]
                for H in P:
                    g=nx.Graph();g.add_nodes_from(range(n));g.add_edges_from(H)
                    yes,em=nx.check_planarity(g);assert yes
                    R.append([list(em.neighbors_cw_order(v)) for v in range(n)])
                out=d|dict(status='CONTROL',pages=[sorted(H)for H in P],rot=R,pages_complete=True,isolated=z,reinsertion_guard=ghost,sealed=[sealed(H,n,x,a,b) for H in P]);native(out)
                return 'drawn',C,out
        return 'timeout',C,None

if __name__=='__main__':
    src=json.load(open(D/'A-rings.json'))['switches'];s=sorted(src.items(),key=lambda a:len(a[1]['edges']))
    for k,d in s:
        for z in [d['anchors'][0],d['center'],d['anchors'][1]]:
            status,c,out=draw(d,z,float(sys.argv[1]),ghost=True)
            print(k,z,status,c,flush=True)
            if out:
                (D/f'unsealed-{k.split("_")[-2]}-{z}.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
                break
