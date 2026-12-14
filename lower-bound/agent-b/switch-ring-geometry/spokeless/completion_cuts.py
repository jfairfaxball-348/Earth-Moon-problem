"""Necessary triangulation-completion CNF with audited lazy Kuratowski cuts."""
from itertools import combinations
from pathlib import Path
import sys,json,time,gzip
import networkx as nx
from pysat.card import CardEnc
from pysat.solvers import Glucose4

D=Path(__file__).resolve().parent
sys.path.insert(0,str(D.parent))
from replay import edge, graph, native, sealed
from fast_planarity import check

def base(d):
    n=d['n'];E=graph(d);K=list(combinations(range(n),2));T=list(combinations(range(n),3))
    cap=3*n-6; deficit=2*cap-len(E); assert deficit>=0
    N=len(K);ix=[{e:i+1+h*N for i,e in enumerate(K)} for h in (0,1)]
    C=[[ix[0][e],ix[1][e]]for e in sorted(E)]
    C.append([ix[0][min(E)]])
    maxvar=2*N
    def card(lits,val,lower=False,guard=None):
        nonlocal maxvar
        z=(CardEnc.atleast if lower else CardEnc.atmost)(lits,bound=val,top_id=maxvar)
        maxvar=max(z.nv,maxvar)
        C.extend(([-guard,*c]if guard else c) for c in z.clauses)
    for h in (0,1):
        page=ix[h]
        card(list(page.values()),cap);card(list(page.values()),cap,True)
        if not deficit:
            C.extend([-page[e]]for e in K if e not in E)
        elif deficit==1:
            card([page[e]for e in K if e not in E],1)
        for u in range(n):
            r=[page[e]for e in K if u in e]
            card(r,3,True);card(r,n-1)
        hit={e:[]for e in K}
        for t in T:
            B=list(combinations(t,2))
            if sum(e not in E for e in B)>deficit:continue
            maxvar+=1;i=maxvar
            C.extend([-i,page[e]]for e in B)
            C.append([i,*(-page[e]for e in B)])
            for e in B:hit[e].append(i)
        for e in K:
            if len(hit[e])<2:C.append([-page[e]])
            else:card(hit[e],2,True,page[e])
    return ix,C

def subdivision(edges):
    """Verify a subdivision by suppressing degree-two vertices."""
    G=nx.Graph(edges)
    if not G or not nx.is_connected(G):return False
    branch=[v for v in G if G.degree(v)!=2]
    if sorted(G.degree(v)for v in branch) not in ([4]*5,[3]*6):return False
    seen=set();H=nx.Graph();H.add_nodes_from(branch)
    for u in branch:
        for v in G[u]:
            z=edge(u,v)
            if z in seen:continue
            seen.add(z);p=u
            while v not in branch:
                w=next(t for t in G[v]if t!=p)
                z=edge(v,w)
                if z in seen:return False
                seen.add(z);p,v=v,w
            if u==v or H.has_edge(u,v):return False
            H.add_edge(u,v)
    return len(seen)==len(edges) and (len(branch)==5 and H.number_of_edges()==10 or len(branch)==6 and H.number_of_edges()==9 and nx.is_bipartite(H))

def receipt(d,P,path):
    E=graph(d);n=d['n'];A=P[0]&E;B=(P[1]&E)-A
    assert A|B==E;R=[]
    for Z in [A,B]:
        G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(Z)
        ok,r=nx.check_planarity(G);assert ok
        R.append([list(r.neighbors_cw_order(v))for v in range(n)])
    x=d['center'];p,q=d['anchors']
    out=d|dict(pages=[sorted(A),sorted(B)],rot=R,sealed=[sealed(Z,n,x,p,q)for Z in [A,B]],pages_complete=True,geometry='VERIFIED')
    native(out);Path(path).write_text(json.dumps(out,separators=(',',':'))+'\n')

def solve(d,secs,prefix):
    V=set(range(d['n']));E=graph(d);ix,C=base(d);L=[];seen=set()
    with Glucose4(bootstrap_with=C,with_proof=True) as S:
        stop=time.monotonic()+secs
        while time.monotonic()<stop:
            S.conf_budget(12000);b=S.solve_limited()
            if b is None:continue
            if not b:
                P=S.get_proof()or []
                if not P or P[-1].strip()!='0':P.append('0')
                assert P!=['0'] or len(L)==0
                G=C+[[-ix[h][e]for e in Q]for h,Q in L]
                mv=max(abs(x)for c in G for x in c)
                with gzip.open(prefix+'.cnf.gz','wt')as f:f.write(f'p cnf {mv} {len(G)}\n'+''.join(' '.join(map(str,c))+' 0\n'for c in G))
                with gzip.open(prefix+'.drat.gz','wt')as f:f.write('\n'.join(P)+'\n')
                Path(prefix+'.cuts.json').write_text(json.dumps(L,separators=(',',':'))+'\n')
                print('UNSAT',len(L),flush=True);return
            m=set(S.get_model());P=[{e for e,i in a.items()if i in m}for a in ix];bad=False
            for h,Z in enumerate(P):
                okay,Q=check(V,Z,witness=True)
                if okay:continue
                Q=sorted(edge(*e)for e in Q);assert subdivision(Q)
                U=tuple(Q)
                for s in (h,1-h):
                    if (s,U) in seen:continue
                    seen.add((s,U));L.append((s,Q));S.add_clause([-ix[s][e]for e in Q])
                bad=True
            if not bad:receipt(d,P,prefix+'.split.json');return
        print('UNKNOWN',len(L),flush=True)

def replay_cnf(d,cutfile,out):
    ix,C=base(d)
    for h,K in json.loads(Path(cutfile).read_text()):
        Q=list(map(tuple,K));assert h in (0,1) and subdivision(Q)
        C.append([-ix[h][e]for e in Q])
    mv=max(abs(x)for c in C for x in c)
    Path(out).write_text(f'p cnf {mv} {len(C)}\n'+''.join(' '.join(map(str,c))+' 0\n'for c in C))

if __name__=='__main__':
    d=json.loads(Path(sys.argv[1]).read_text())
    if sys.argv[2]=='replay':replay_cnf(d,*sys.argv[3:])
    else:solve(d,float(sys.argv[2]),sys.argv[3])
