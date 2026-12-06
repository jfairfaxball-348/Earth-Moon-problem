"""Jointly synthesize a planar redesign and a weighted independent-set certificate."""
import argparse,collections,itertools,json,random,time
from pathlib import Path
import networkx as nx
from pysat.card import CardEnc,EncType
from pysat.solvers import Solver
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'2026-12-06-colour-guided-polygon-pockets'))
from pockets import Master,disk_candidates,deck,edge,adj,nine_core_size,solve

def overweight(A,W,r=None,limit=120):
    p=[u for u,w in enumerate(W) if w];H=[u for u in p if W[u]==2]
    if r:r.shuffle(H);r.shuffle(p)
    M=sum(1<<u for u in p);L=[];seen=set()
    def emit(key):
        z=tuple(sorted(key))
        if z not in seen:seen.add(z);L.append(z)
        return limit is not None and len(L)>=limit
    for u,v in itertools.combinations(H,2):
        if not(A[u]>>v&1) and emit(((u,2),(v,2))):return L
    for u in H:
        V=M&~A[u]&~(1<<u)
        while V:
            b=V&-V;V^=b;v=b.bit_length()-1;q=V&~A[v]
            while q:
                x=q&-q;q^=x;w=x.bit_length()-1
                if emit(((u,2),(v,1),(w,1))):return L
    def go(P,U,k):
        if k==0:return emit(tuple((u,1) for u in P))
        while U.bit_count()>=k:
            b=U&-U;U^=b;x=b.bit_length()-1
            if go((*P,x),U&~A[x],k-1):return True
        return False
    go((),M,4)
    return L

def overweight_k(A,W,cap,limit=100):
    if cap==3 and max(W,default=0)<=2:return overweight(A,W,limit=limit)
    U=sum(1<<u for u,w in enumerate(W) if w);S=set();R=[]
    def go(L,M,t):
        if t>cap:
            W0=sorted(L,key=lambda u:W[u])
            for u in tuple(W0):
                if t-W[u]>cap:
                    W0.remove(u);t-=W[u]
            k=tuple(sorted((u,W[u]) for u in W0))
            if k not in S:S.add(k);R.append(k)
            return limit is not None and len(R)>=limit
        while M:
            x=M&-M;M^=x;u=x.bit_length()-1
            if go((*L,u),M&~A[u],t+W[u]):return True
        return False
    go((),U,0)
    return R

def main():
    p=argparse.ArgumentParser();p.add_argument('roots',nargs='+');p.add_argument('--out',required=True,type=Path)
    p.add_argument('--seconds',type=int,default=294);p.add_argument('--seed',type=int,default=191930);p.add_argument('--cap',type=int,choices=(3,4,5),default=3)
    a=p.parse_args();cap=a.cap;peak=9*cap+1;D=a.out;D.mkdir(exist_ok=True,parents=True);T=time.monotonic()+a.seconds;r=random.Random(a.seed)
    roots=[];K=collections.Counter();best={}
    for f in a.roots:
        z=json.loads(Path(f).read_text());n=z['n'];P=[{tuple(e) for e in z[f'edges_part{i}']} for i in (1,2)]
        assert not P[0]&P[1] and all(nx.check_planarity(nx.Graph(sorted(W)))[0] for W in P)
        E=P[0]|P[1];c=z.get('colouring9')
        if not c:
            b,c,*_=solve(n,E,9,6);assert b=='SAT'
        w=z.get('vertex_weights');fromcap=z.get('independent_weight_cap',2 if w else None)
        if w is not None:
            w=[min(cap-1,round(v*cap/fromcap)) for v in w]
        roots.append(dict(f=f,n=n,P=P,c=c,stock=[disk_candidates(n,W,r,900) for W in P],A=[],w=w))
    def save(st):
        (D/'status.json').write_text(json.dumps(dict(state=st,stats=dict(K),best=best)))
    while roots and time.monotonic()<T-.75:
        h=r.choice(roots);f,n,P,c,B=(h[x] for x in ('f','n','P','c','stock'))
        cert=best.get(str(n),[0])[0]
        target=r.randrange(8*cap+1,peak+1)
        if cert and r.random()<.65:target=min(peak,cert+1)
        X=deck(P,B,r,c);M=Master(n,P,X,r.choice((21,min(n,34),max(21,n-5))))
        Q={(u,w):M.pool.id(('weight-threshold',u,w)) for u in range(n) for w in range(1,cap)}
        F=M.base[0]|M.base[1];poss=F|M.dynamic.keys()
        active=[]
        for u in range(n):
            # At least one light unit whenever a vertex is heavy.
            active.extend(Q[u,w] for w in range(1,cap))
            for w in range(2,cap):M.F.append([-Q[u,w],Q[u,w-1]])
        M.F.extend(CardEnc.atleast(active,bound=target,vpool=M.pool,encoding=EncType.seqcounter).clauses)
        # An absent potential edge already rules out heavy-heavy.
        for u,v in itertools.combinations(range(n),2):
            if (u,v) not in poss:
                for t in range(2,cap): 
                    k=cap+1-t
                    if 1<=k<cap:M.F.append([-Q[u,t],-Q[v,k]])
        if r.random()<.45:
            C=r.randint(3,6);T0=[Q[u,cap-1] for u in range(n)]
            M.F.extend(CardEnc.atleast(T0,bound=C,vpool=M.pool,encoding=EncType.seqcounter).clauses)
        def clause(L):
            E=set(itertools.combinations(sorted(u for u,w in L),2))
            if E&F:return None
            return [*[-Q[u,w] for u,w in L],*sorted({v for e in E for v in M.dynamic.get(e,())})]
        K['weight-decks']+=1
        end=min(T,time.monotonic()+17)
        with Solver(name='cadical195',bootstrap_with=M.F) as s:
            if h['w'] is not None:
                guide=h['w'][:]
                new=[u for u in range(n) if guide[u]<cap-1];r.shuffle(new)
                deg=adj(n,P[0]|P[1])
                new.sort(key=lambda u:(deg[u].bit_count()+r.random()*6),reverse=True)
                q=max(0,target-sum(guide))
                for u in new[:q]:guide[u]+=1
                s.set_phases([x if t<=guide[u] else -x for (u,t),x in Q.items()])
            seen=set()
            def push(L):
                if L in seen:return
                seen.add(L);D0=clause(L)
                if D0 is not None:s.add_clause(D0)
            for L in h['A'][-1000:]:push(L)
            while time.monotonic()<end-.4:
                s.conf_budget(10000);b=s.solve_limited()
                if b is None:K['model-caps']+=1;continue
                if not b:K['finite-deck-ended']+=1;break
                S={x for x in s.get_model() if x>0};P1=M.graph(S);E1=P1[0]|P1[1]
                W=[sum(Q[u,w] in S for w in range(1,cap)) for u in range(n)]
                A=adj(n,E1);Z=overweight_k(A,W,cap,95)
                K['weighted-designs']+=1
                if Z:
                    for G in Z:push(G)
                    h['A']=(h['A']+Z)[-1800:];K['violated-independent-sets']+=len(Z)
                    continue
                q=nine_core_size(A);assert q>=21 and sum(W)>=target
                assert all(nx.check_planarity(nx.Graph(sorted(U)))[0] for U in P1)
                assert not(P1[0]&P1[1]);K['literal-weight-certificates']+=1
                if sum(W)>=peak:
                    z,c1,*_=solve(n,E1,10,min(5,max(.08,T-time.monotonic()-.15)))
                    (D/('weight-reserve.json' if z=='SAT' else 'weight-needs-upper.json')).write_text(json.dumps(
                        dict(n=n,edges_part1=sorted(P1[0]),edges_part2=sorted(P1[1]),vertex_weights=W,independent_weight_cap=cap,colouring10=c1)))
                    save('literal-candidate');return
                z,c1,*_=solve(n,E1,9,min(4,max(.09,T-time.monotonic()-.15)))
                if z=='UNSAT':
                    b,w,*_=solve(n,E1,10,min(4,max(.08,T-time.monotonic()-.12)))
                    (D/('weight-reserve.json' if b=='SAT' else 'weight-needs-upper.json')).write_text(json.dumps(
                        dict(n=n,edges_part1=sorted(P1[0]),edges_part2=sorted(P1[1]),vertex_weights=W,independent_weight_cap=cap,colouring10=w)))
                    save('literal-candidate');return
                score=[sum(W),q,len(E1)]
                if z=='SAT' and (str(n) not in best or score>best[str(n)]):
                    best[str(n)]=score;h['P']=P1;h['c']=c1;h['w']=W;h['stock']=[disk_candidates(n,E,r,650) for E in P1]
                    (D/f'weighted-{n}.json').write_text(json.dumps(dict(n=n,edges_part1=sorted(P1[0]),edges_part2=sorted(P1[1]),
                         source=f,vertex_weights=W,independent_weight_cap=cap,colouring9=c1,nine_core=q)))
                    save('working')
                break
        save('working')
    save('bounded');print(dict(K),best,flush=True)
if __name__=='__main__':main()
