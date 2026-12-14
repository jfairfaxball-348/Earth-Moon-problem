"""Generate both pages, with an actual five-site one-anchor component on page zero."""
import itertools as I,json,time,sys
from pathlib import Path
import networkx as nx
from pysat.solvers import Cadical195
from pysat.card import CardEnc
from fast_planarity import check
from replay import edge,pairs,matching,native,sealed
D=Path('B-switch-rings');n=int(sys.argv[1]);S=set(range(5));x,p,q=3,4,n-1;T=set(range(5,n));V=S|T
guard=edge(p,q);K=pairs(S)-{edge(p,x)};allT=pairs(T);cross={edge(s,t)for s,t in I.product(S,T)}-{edge(x,q)}
idx={e:i+1 for i,e in enumerate(sorted(cross))};m=len(idx)
J={e:(m+2*i+1,m+2*i+2)for i,e in enumerate(sorted(allT))}
def choices(e):
    if e in idx:return [idx[e]]
    if e in J:return list(J[e])
    return []
required={edge(x,t)for t in T-{q}}|{guard}
C=[[idx[e]]for e in sorted(required)]+[[-a,-b]for a,b in J.values()]
for U in I.combinations(V,3):
    F=pairs(U)
    if F&K or F&required:continue
    clause=sum((choices(e)for e in F),[]);assert clause;C.append(clause)
v=m+2*len(J)
for p0,M in [(0,3*len(T)-6),(1,3*n-6)]:
    lit=[j[p0]for j in J.values()]+(list(idx.values()) if p0 else [])
    B=CardEnc.atmost(lit,bound=M,top_id=v);C+=B.clauses;v=B.nv
# Each non-neighbourhood of an outside site is a true clique. K8 in T−q is forbidden (adds x).
# Encode each forbidden all-edge clause using auxiliaries representing union presence.
Y={}
for e,(a,b) in J.items():
    v+=1;Y[e]=v;C += [[-a,v],[-b,v],[a,b,-v]]
for U in I.combinations(sorted(T-{q}),8):C.append([-Y[e] for e in pairs(U)])
with Cadical195(bootstrap_with=C) as sol:
    t=time.monotonic()+float(sys.argv[2]);counts=[0,0,0]
    while time.monotonic()<t:
        sol.conf_budget(6000); ans=sol.solve_limited()
        if ans is None:continue
        if not ans:
            print('scoped-unsat',counts,flush=True);break
        m=set(sol.get_model())
        P=[K|{e for e,j in J.items()if j[0]in m},{e for e,j in J.items()if j[1]in m}|{e for e,i in idx.items()if i in m}]
        bad=False
        for h,A in enumerate(P):
            ok,L=check(V,A,witness=True)
            if not ok:
                B=[]
                for uv in L:
                    z=edge(*uv)
                    if z in idx and z not in required:B.append(-idx[z])
                    if z in J:B.append(-J[z][h])
                bad=True;counts[h]+=1
                if not B:print('fixed Kuratowski',h,L,flush=True);raise SystemExit
                sol.add_clause(B)
        if bad:continue
        E=P[0]|P[1]; F=pairs(V)-E;F0={z for z in F if x not in z};counts[2]+=1
        if matching(V-{x},F0)!=n-10:
            sol.add_clause([-j if j in m else j for j in [*idx.values(),*(w for y in J.values()for w in y)]])
            continue
        R=[];W=[]
        for A in P:
            G=nx.Graph();G.add_nodes_from(V);G.add_edges_from(A)
            ok,r=nx.check_planarity(G);assert ok
            R.append([list(r.neighbors_cw_order(i)) for i in range(n)])
        for z in (p,q):
            G=nx.Graph();G.add_nodes_from(V-{x,z});G.add_edges_from(e for e in F0 if z not in e)
            mp=nx.max_weight_matching(G,maxcardinality=True)
            if len(mp)!=n-11:continue
            c=[(x,z),*mp];used={u for A in c for u in A}
            c+=[(u,)for u in V-used];w=[-1]*n
            for i,A in enumerate(c):
                for u in A:w[u]=i
            assert len(c)==9;W.append(w)
        if len(W)<2:
            sol.add_clause([-j if j in m else j for j in [*idx.values(),*(w for y in J.values()for w in y)]])
            continue
        d=dict(n=n,edges=sorted(E),pages=[sorted(p)for p in P],rot=R,center=x,anchors=[p,q],word9=W[0],words=W,sealed=[sealed(A,n,x,p,q)for A in P],status='CONTROL',pages_complete=True)
        native(d);(D/'bipyramid-switch.json').write_text(json.dumps(d,separators=(',',':'))+'\n')
        print('native',counts,flush=True);break
    else:print('timeout',counts,flush=True)
