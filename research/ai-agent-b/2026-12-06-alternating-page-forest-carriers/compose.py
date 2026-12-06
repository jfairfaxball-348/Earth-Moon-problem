"""Compose cyclic systems of colour roles through page-wise forest gluing."""
import argparse,collections,itertools,json,random,time
from pathlib import Path
import networkx as nx
from pysat.solvers import Solver
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'2026-12-06-constructive-multiport-grafts'))
from tunnel import edge,adj,nine_core_size,solve
from port_relations import relation,all_partitions
from functools import lru_cache
from graft import whole_faces

def cofacial(n,P):
    R={}
    for j,W in enumerate(P):
        for F in whole_faces(n,W):
            for e in itertools.combinations(sorted(set(F)),2):
                if e not in P[0] and e not in P[1]:R.setdefault(e,set()).add(j)
    return R

class DSU:
    def __init__(self,n):self.p=list(range(n));self.s=[1]*n
    def find(self,a):
        while self.p[a]!=a:
            self.p[a]=self.p[self.p[a]];a=self.p[a]
        return a
    def link(self,a,b):
        x,y=self.find(a),self.find(b)
        if x==y:return False
        if self.s[x]<self.s[y]:x,y=y,x
        self.p[y]=x;self.s[x]+=self.s[y]
        return True

def tile(path,ports):
    z=json.loads(Path(path).read_text());n=z['n'];P=[{tuple(e) for e in z[f'edges_part{j}']} for j in (1,2)]
    assert len(set(ports))==len(ports) and all(u in range(n) for u in ports)
    A=[]
    for W in P:
        G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(W);assert nx.check_planarity(G)[0]
        A.append(list(nx.connected_components(G)))
    assert not(P[0]&P[1])
    C,done=relation(n,P[0]|P[1],ports);assert done and C
    return dict(n=n,P=P,parts=A,ports=ports,projection=C,path=path)

def norm(c):
    D={};return tuple(D.setdefault(u,len(D)) for u in c)

@lru_cache(None)
def port_patterns(k):
    return all_partitions(k,set())

def wire_solve(tuples,r,T,known=()):
    ports=sorted(set(v for _,P in tuples for v in P));num={u:i for i,u in enumerate(ports)}
    n=len(ports);V=lambda u,c:9*num[u]+c+1
    E={};F=[]
    for u in ports:
        A=[V(u,c) for c in range(9)];F.append(A);F.extend([-a,-b] for a,b in itertools.combinations(A,2))
    def eq(a,b):
        k=edge(a,b)
        if k in E:return E[k]
        i=E[k]=9*n+len(E)+1
        for c in range(9):
            u,v=V(a,c),V(b,c);F.extend(([-i,-u,v],[-i,u,-v],[i,-u,-v]))
        return i
    for d,P in tuples:
        # Set the status of each partition, independent of the chosen
        # names of the nine colours.
        S=port_patterns(len(P))
        for C in S:
            if C in d['projection']:continue
            F.append([(-1 if C[j]==C[k] else 1)*eq(P[j],P[k]) for j,k in itertools.combinations(range(len(P)),2)])
    for u,v in known:F.append([-eq(u,v)])
    # Global symmetry: the first wire can use 0 in a nine-colouring.
    F.append([V(ports[0],0)])
    with Solver(name='cadical195',bootstrap_with=F) as s:
        s.set_phases([V(u,r.randrange(9)) for u in ports])
        s.conf_budget(10000);b=s.solve_limited()
        if b is None:return 'UNKNOWN',None
        if not b:return 'UNSAT',None
        R=set(s.get_model());C={u:next(j for j in range(9) if V(u,j) in R) for u in ports}
        return 'SAT',C

def search(tiles,r,k,mode,guided=None):
    # Choose an orientation for each tile and start with its literal
    # connected components as the two independent DSU partitions.
    T=[r.choice(tiles) for _ in range(k)]
    shift=[];n=0
    for g in T:shift.append(n);n+=g['n']
    B=[DSU(n),DSU(n)];D=DSU(n);A=DSU(k);ports=[];owners={};turn=[]
    for i,g in enumerate(T):
        z=shift[i];j=r.randrange(2);turn.append(j)
        for u in g['ports']:ports.append(z+u);owners[z+u]={i}
        for k0 in (0,1):
            for U in g['parts'][k0^j]:
                a=min(U)
                for u in U-{a}:B[k0].link(z+u,z+a)
    L=[];cycles=0;active={}
    for iteration in range(len(ports)*2):
        if guided is not None:
            if time.monotonic()>guided-.4:break
            if iteration%4==0:
                wire=[(g,tuple(D.find(shift[i]+u) for u in g['ports'])) for i,g in enumerate(T)]
                code,v=wire_solve(wire,r,guided)
                if code=='UNSAT':break
                if code=='SAT':active=v
        # A successful merge is a 1-sum on each page. It may complete
        # a cycle in the tile quotient even though it ties different
        # page components, since some tiles have different splits.
        rows=[]
        for _ in range(55):
            u,v=r.sample(ports,2);x,y=D.find(u),D.find(v)
            if x==y or owners[x]&owners[y]:continue
            if B[0].find(u)==B[0].find(v) or B[1].find(u)==B[1].find(v):continue
            i,j=min(owners[x]),min(owners[y])
            ring=A.find(i)==A.find(j)
            clash=x in active and y in active and active[x]!=active[y]
            score=(2.5 if mode and ring else 0)+(0.8 if clash else 0)+r.random()-0.17*(len(owners[x])+len(owners[y]))
            rows.append((score,u,v,x,y,i,j,ring))
        if not rows:break
        _,u,v,x,y,i,j,ring=max(rows)
        W=owners[x]|owners[y];D.link(u,v);key=D.find(u);owners[key]=W
        x0,y0=active.pop(x,None),active.pop(y,None)
        if x0 is not None and x0==y0:active[key]=x0
        assert B[0].link(u,v) and B[1].link(u,v)
        A.link(i,j);cycles+=ring;L.append((u,v))
    U=sorted({D.find(u) for u in range(n)});I={u:i for i,u in enumerate(U)};M=[I[D.find(u)] for u in range(n)]
    P=[]
    for j in (0,1):
        Q={edge(M[a+shift[i]],M[b+shift[i]]) for i,g in enumerate(T) for a,b in g['P'][j^turn[i]]}
        assert all(a!=b for a,b in Q);P.append(Q)
    P[1]-=P[0]
    W=[(g,tuple(M[shift[i]+u] for u in g['ports'])) for i,g in enumerate(T)]
    assert all(len(set(F))==len(F) for _,F in W)
    C=dict(tiles=[g['path'] for g in T],shifts=shift,swaps=turn,vertex_identifications=L,outer_cycles=cycles)
    return len(U),P,W,M,T,C

def lift(n,T,W,M,C,offs):
    B=[None]*n
    for i,((g,P),q) in enumerate(zip(W,T)):
        c=tuple(C[x] for x in P);r=norm(c)
        base=g['projection'][r];t={r[j]:c[j] for j in range(len(r))}
        free=[x for x in range(9) if x not in set(t.values())]
        for u,v in enumerate(base):
            if v not in t:t[v]=free.pop()
            w=M[offs[i]+u];x=t[v];assert B[w] in (None,x);B[w]=x
    assert all(x is not None for x in B)
    return B

def literal(n,P):
    assert not(P[0]&P[1])
    for E in P:
        G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(E);assert nx.check_planarity(G)[0]

def main():
    p=argparse.ArgumentParser();p.add_argument('--tile',nargs=2,action='append',required=True,metavar=('PATH','PORTS'))
    p.add_argument('--out',required=True,type=Path);p.add_argument('--seconds',type=int,default=260)
    p.add_argument('--seed',type=int,default=184721);p.add_argument('--arms',default='5,7,9,12,15,18')
    p.add_argument('--augment',type=int,default=5);p.add_argument('--guided',action='store_true');p.add_argument('--promote',action='store_true');a=p.parse_args()
    D=a.out;D.mkdir(exist_ok=True,parents=True);r=random.Random(a.seed);T0=time.monotonic()+a.seconds
    K=collections.Counter();Ar=[int(v) for v in a.arms.split(',')];O=collections.Counter();best=None;best_pressure=None;project_cache={}
    tiles=[tile(path,tuple(map(int,P.split(',')))) for path,P in a.tile]
    def save(state):
        (D/'status.json').write_text(json.dumps(dict(state=state,stats=dict(K),orders=dict(O),best=best)))
    def record(n,P,c,meta,edges0,name):
        literal(n,P)
        if c is not None:assert all(c[u]!=c[v] for u,v in P[0]|P[1])
        return dict(n=n,edges_part1=sorted(P[0]),edges_part2=sorted(P[1]),graft=meta,new_edges=edges0,**{name:c})
    while time.monotonic()<T0-1:
        h=r.choice(Ar);n,P,W,M,T,meta=search(tiles,r,h,r.random()<.9,T0 if a.guided else None)
        K['assemblies']+=1;O[n]+=1
        if meta['outer_cycles']<=0:continue
        K['cyclic_scaffolds']+=1
        v,x=wire_solve(W,r,T0);K['projected-'+v]+=1
        if v=='UNKNOWN':continue
        c=None if v=='UNSAT' else lift(n,T,W,M,x,meta['shifts'])
        if c:assert all(c[u]!=c[v] for u,v in P[0]|P[1])
        A=set();moves=[];promotions=[]
        local={}
        if a.promote:
            for i,(off,g) in enumerate(zip(meta['shifts'],T)):
                for v in range(g['n']):local.setdefault(M[off+v],[]).append((i,v))
        def enable(u):
            if u in x:return True
            # An unpromoted label belongs to one tile because all merged
            # stubs began as ports. Keep the exact role signature.
            U=local.get(u,[])
            if len(U)!=1:return False
            i,v=U[0];g,P=W[i]
            if len(P)>=6:return False
            ports=(*g['ports'],v);key=(g['path'],ports)
            Q=project_cache.get(key)
            if Q is None:
                c0,done=relation(g['n'],g['P'][0]|g['P'][1],ports)
                if not done:return False
                Q=dict(g,ports=ports,projection=c0);project_cache[key]=Q
            W[i]=(Q,(*P,u));promotions.append((i,v,u));K['fresh-role-promotions']+=1
            return True
        for j in range(a.augment+1):
            if c is None:
                if time.monotonic()>T0-.4:break
                if solve(n,P[0]|P[1],9,min(2,max(.1,T0-time.monotonic()-.2)))[0]=='SAT':
                    raise AssertionError('projected exact relation is inconsistent with actual graph')
                u,w=solve(n,P[0]|P[1],10,min(5,max(.12,T0-time.monotonic()-.2)))
                z=record(n,P,w,meta,moves,'colouring10')
                (D/('forest-reserve.json' if u=='SAT' else 'forest-needs-upper.json')).write_text(json.dumps(z))
                save('literal-candidate');return
            E=P[0]|P[1];core=nine_core_size(adj(n,E))
            score=(meta['outer_cycles'],core,len(E)-5*n)
            meta['promotions']=promotions[:]
            if best is None or score>tuple(best):
                best=list(score);z=record(n,P,c,meta,moves,'colouring9')
                (D/'best-literal.json').write_text(json.dumps(z));save('working')
            score_p=(len(A),len(promotions),meta['outer_cycles'],core)
            if moves and (best_pressure is None or score_p>best_pressure):
                best_pressure=score_p
                (D/'best-pressure.json').write_text(json.dumps(record(n,P,c,meta,moves,'colouring9')))
            if j==a.augment or time.monotonic()>T0-.55:break
            L=cofacial(n,P)
            R=[q for q in L if (a.promote or set(q)<=set(x)) and c[q[0]]==c[q[1]]]
            if not R:break
            H0=adj(n,E)
            e=max(r.sample(R,min(8,len(R))),key=lambda e:(H0[e[0]]&H0[e[1]]).bit_count()+2*r.random())
            b=r.choice(sorted(L[e]));Q=P[b]|{e}
            if not nx.check_planarity(nx.Graph(sorted(Q)))[0]:break
            if a.promote and not all(enable(u) for u in e):break
            P[b]=Q;A.add(e);moves.append((e,b));K['added-role-inequality']+=1
            q,x=wire_solve(W,r,T0,A);K['augmented-'+q]+=1
            if q=='UNKNOWN':break
            c=None if q=='UNSAT' else lift(n,T,W,M,x,meta['shifts'])
        if K['assemblies']%30==0:save('working')
    save('bounded');print(dict(K),flush=True)
if __name__=='__main__':main()
