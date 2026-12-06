"""Exact independent-five descent on actual saturated two-page graphs."""
import argparse,collections,itertools,json,math,random,time
from pathlib import Path
import networkx as nx
import importlib.util
_source=Path(__file__).resolve().parent.parent/'2026-12-06-compact-triple-saturated-scout'/'scout.py'
_spec=importlib.util.spec_from_file_location('compact_bands',_source)
_m=importlib.util.module_from_spec(_spec);_spec.loader.exec_module(_m)
build,donor,faces,adj,edge,face,moves=(_m.build,_m.donor,_m.faces,_m.adj,_m.edge,_m.face,_m.moves)
def bits(x):
    while x:
        y=x&-x;x^=y;yield y.bit_length()-1
def count(A,M,t):
    if t==0:return 1
    if t==1:return M.bit_count()
    r=0
    while M.bit_count()>=t:
        b=M&-M;M^=b;u=b.bit_length()-1
        r+=count(A,M&~A[u],t-1)
    return r

def init(q,rng):
    Z=build([q],rng,12)
    A=list(Z[0][1]);B=list(Z[1][1])
    for _ in range(200):
        U,V=rng.choice(A),rng.choice(B)
        if set(U)&set(V):continue
        break
    else:raise AssertionError('could not choose disjoint singleton insertion sockets')
    E=[];F=[]
    for (P,Q),(a,b,c) in zip(Z,(U,V)):
        T={(a,36),(b,36),(c,36)}
        E.append(P|T);F.append((Q-{(a,b,c)})|{face(a,b,36),face(a,c,36),face(b,c,36)})
    assert not(E[0]&E[1]) and len(E[0]|E[1])==210
    return E,F

def main():
    a=argparse.ArgumentParser();a.add_argument('root',type=Path);a.add_argument('--out',type=Path,required=True);a.add_argument('--seconds',type=float,default=184);a.add_argument('--seed',type=int,default=174037);a.add_argument('--unlock',action='store_true');a.add_argument('--warm',type=Path);a.add_argument('--degree-penalty',type=float,default=18);p=a.parse_args()
    T=time.monotonic()+p.seconds;r=random.Random(p.seed);o=p.out;o.mkdir(exist_ok=True,parents=True)
    q=donor(json.loads(p.root.read_text()));S=collections.Counter();N=37;full=(1<<N)-1;best=None;best_seed=None
    def save(state): (o/'status.json').write_text(json.dumps(dict(state=state,counts=dict(S),independent_five_best=best)))
    def cert(E,A,N0):
        assert count(A,full,5)==N0
        G=E[0]|E[1]
        assert len(G)==210 and not E[0]&E[1]
        assert all(nx.check_planarity(nx.Graph(sorted(X)))[0] for X in E)
        d=dict(n=N,edges_part1=sorted(E[0]),edges_part2=sorted(E[1]),independent_five_count=N0)
        (o/'best-literal.json').write_text(json.dumps(d))
        if N0:return
        b,c,*_=solve(N,G,10,max(.09,min(8,T-time.monotonic()-.25)))
        (o/('independent-reserve.json' if b=='SAT' else 'independent-needs-upper.json')).write_text(json.dumps(dict(d,colouring10=c)))
    def hydrate(G):
        M=[]
        for E in G:
            b,R=nx.check_planarity(nx.Graph(sorted(E)));assert b
            W=faces([list(R.neighbors_cw_order(u)) for u in range(N)])
            assert all(len(u)==3 for u in W)
            M.append({face(*u) for u in W})
        return [x.copy() for x in G],M
    if p.warm:
        z=json.loads(p.warm.read_text());assert z['n']==37
        best_seed=[{tuple(e) for e in z[f'edges_part{i}']} for i in (1,2)]
        assert len(best_seed[0]|best_seed[1])==210 and not best_seed[0]&best_seed[1]
    for j0 in range(100000):
        if time.monotonic()>T-.55:break
        warm=best_seed is not None and p.warm and (j0==0 or r.random()<.81)
        E,F=hydrate(best_seed) if warm else init(q,r)
        G=E[0]|E[1];A=adj(N,G);d=[u.bit_count() for u in A]
        I=count(A,full,5);S['starts']+=1
        if best is None or I<best:
            best=I;best_seed=[x.copy() for x in E];cert(E,A,I)
            if not I:save('reserve');return
        for k0 in range(1200 if warm else 880):
            if time.monotonic()>T-.55:break
            j=r.randrange(2);M=moves(F[j],E[j]);V=None;D=[]
            for a,b in r.sample(list(M),min(13 if warm else 8,len(M))):
                x,y=M[a,b];e=(a,b);f=edge(x,y)
                if x==y or f in E[j]:continue
                if f in E[1-j]:
                    if V is None:V=moves(F[1-j],E[1-j])
                    if edge(*V[f])!=e:continue
                    swap=True;delta=0;dd=0
                else:
                    if not p.unlock and (b<12 or max(f)<12):continue
                    swap=False
                    X=full&~(A[a]|A[b]|(1<<a)|(1<<b))
                    Y=full&~(A[x]|A[y]|(1<<x)|(1<<y))
                    # The quadrilateral boundary excludes a,b from Y and
                    # x,y from X. Thus the two independent-triple counts
                    # are unchanged by the opposite diagonal operation.
                    assert not X&((1<<x)|(1<<y)) and not Y&((1<<a)|(1<<b))
                    delta=count(A,X,3)-count(A,Y,3)
                    w=lambda n:max(0,9-n)**2
                    dd=w(d[a]-1)+w(d[b]-1)+w(d[x]+1)+w(d[y]+1)-w(d[a])-w(d[b])-w(d[x])-w(d[y])
                cost=delta+p.degree_penalty*dd+(r.random()-.5)*(9 if k0%110<65 else 24)
                D.append((cost,delta,e,f,swap))
            if not D:continue
            co,dp,e,f,swap=min(D);temp=1.2+(14 if warm else 52)*max(0,1-k0/(1200 if warm else 880))
            if co>0 and r.random()>math.exp(-co/temp):continue
            a,b=e;x,y=f;E[j]=(E[j]-{e})|{f}
            F[j]=F[j]-{face(a,b,x),face(a,b,y)}|{face(x,y,a),face(x,y,b)}
            if swap:
                E[1-j]=(E[1-j]-{f})|{e}
                F[1-j]=F[1-j]-{face(x,y,a),face(x,y,b)}|{face(a,b,x),face(a,b,y)}
                S['ownership-swaps']+=1
            else:
                A[a]^=1<<b;A[b]^=1<<a;A[x]^=1<<y;A[y]^=1<<x
                d[a]-=1;d[b]-=1;d[x]+=1;d[y]+=1
            I+=dp;S['accepted']+=1
            if min(d)>=9:S['full-nine-core']+=1
            if S['accepted']%1000==0:
                assert I==count(A,full,5);S['periodic-exact-recounts']+=1;save('running')
            if I<best:
                best=I;best_seed=[X.copy() for X in E];S['strict-improvements']+=1
                (o/'best-unvalidated.json').write_text(json.dumps(dict(n=N,edges_part1=sorted(E[0]),edges_part2=sorted(E[1]),claimed_independent_five_count=I)))
                if I%41<3 or I==0:
                    cert(E,A,I);S['literal-best-checked']+=1;save('running')
                if I==0:save('reserve');return
        save('running')
    if best_seed is not None:cert(best_seed,adj(N,best_seed[0]|best_seed[1]),best)
    save('bounded');print(dict(S),best,flush=True)
if __name__=='__main__':main()
