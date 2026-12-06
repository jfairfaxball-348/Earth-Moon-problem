"""Nonlocal planar disk replacements with exact colour-counterexample feedback."""
import argparse,collections,functools,itertools,json,random,time
from pathlib import Path
import networkx as nx
from pysat.formula import IDPool
from pysat.card import CardEnc,EncType
from pysat.solvers import Solver
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'2026-12-06-constructive-multiport-grafts'))
from tunnel import edge,adj,nine_core_size,solve as colour
from graft import whole_faces
def solve(n,E,k,t):
    b,w=colour(n,E,k,t)
    return b,w,None,None

def boundary(H):
    B=[e for e,m in H.items() if m==1]
    A=collections.defaultdict(list)
    for u,v in B:A[u].append(v);A[v].append(u)
    if not A or any(len(b)!=2 for b in A.values()):return None
    u=min(A);v=min(A[u]);C=[u];old=u
    while v!=u and v not in C:
        C.append(v);x,y=A[v];old,v=v,y if x==old else x
    if len(C)!=len(A) or v!=u:return None
    return tuple(C)

def disk_candidates(n,E,r,samples):
    F=whole_faces(n,E)
    B=[{edge(u,v) for u,v in zip(W,W[1:]+W[:1])} if len(set(W))==len(W) and 3<=len(W)<=8 else set() for W in F]
    Q=collections.defaultdict(list)
    for i,H in enumerate(B):
        for e in H:Q[e].append(i)
    A=[{j for e in H for j in Q[e] if j!=i and B[j]} for i,H in enumerate(B)]
    K={}
    good=[i for i in range(len(F)) if B[i]]
    for _ in range(samples):
        i=r.choice(good);L={i};Y=collections.Counter(B[i]);V=set(F[i])
        if len(F[i])>3:K[(i,)]=(F[i],frozenset(),frozenset((i,)))
        for t in range(r.choice((2,3,4,5))):
            R=list(set.union(*(A[j] for j in L))-L);r.shuffle(R)
            for j in R[:12]:
                if len({e for e in B[j] if Y.get(e)==1})!=1 or len(set(F[j])&V)!=2:continue
                C=Y.copy();C.update(B[j]);W=boundary(C)
                if not W or len(W)>8:continue
                assert set(W)==V|set(F[j]);V=set(W);L.add(j);Y=C
                key=tuple(sorted(L))
                K.setdefault(key,(W,frozenset(e for e,c in C.items() if c==2),frozenset(L)));break
            else:break
    return list(K.values())

@functools.lru_cache(None)
def patterns(k,i,j):
    if j<=i+2:return (frozenset(),)
    R=set()
    for x in range(i+1,j):
        W=set()
        if x>i+1:W.add((i,x))
        if j>x+1:W.add((x,j))
        for A,B in itertools.product(patterns(k,i,x),patterns(k,x,j)):R.add(A|B|W)
    return tuple(sorted(R,key=lambda u:tuple(sorted(u))))

def fills(C):
    return [{edge(C[i],C[j]) for i,j in Y} for Y in patterns(len(C),0,len(C)-1)]

def deck(P,stock,r,C):
    Y=[];used=[set(),set()]
    for j in (0,1):
        A=stock[j][:];r.shuffle(A)
        target=max(3,len(P[j])//r.randint(10,18))
        def hot(z):
            P0=z[0];return r.random()*10+sum(C[u]==C[v] for u,v in itertools.combinations(P0,2))
        A.sort(key=hot,reverse=True)
        for D in A:
            U,I,B=D
            if len(used[j]&B):continue
            used[j]|=B;Y.append((j,U,I))
            if sum(a==j for a,b,c in Y)>=target:break
    return Y

class Master:
    def __init__(self,n,P,D,mincore,protect=(),weight=None):
        self.n=n;self.pool=IDPool();V=self.pool.id;self.F=[]
        P0=[W.copy() for W in P]
        for j,U,I in D:P0[j]-=I
        self.base=P0;E=P0[0]|P0[1];self.dynamic=collections.defaultdict(list);self.opts={}
        for t,(j,U,I) in enumerate(D):
            L=[*fills(U),set(I)];seen=set();C=[]
            for Q in L:
                if Q&E:continue
                f=frozenset(Q)
                if f in seen:continue
                seen.add(f);x=V(('disk',t,tuple(sorted(f))))
                self.opts[x]=(j,f);C.append(x)
                for e in Q:self.dynamic[e].append(x)
            assert C
            self.F.extend(CardEnc.equals(C,bound=1,vpool=self.pool,encoding=EncType.seqcounter).clauses)
        for l in self.dynamic.values():
            if len(l)>1:self.F.extend(CardEnc.atmost(l,bound=1,vpool=self.pool,encoding=EncType.seqcounter).clauses)
        self.F.extend(self.core(E,mincore))
        for e in protect:
            if e not in E:self.F.append(list(self.dynamic.get(e,())))
        if weight:
            positive=[u for u,v in enumerate(weight) if v]
            assert sum(weight)==17 and set(weight)<={0,1,2}
            for k in (2,3):
                for W in itertools.combinations(positive,k):
                    q=sum(weight[u] for u in W)
                    if q<=2 or any(q-weight[u]>2 for u in W):continue
                    T=set(itertools.combinations(W,2))
                    if T&E:continue
                    self.F.append(sorted({z for e in T for z in self.dynamic.get(e,())}))
    def core(self,E,mincore):
        V=self.pool.id;F=[]
        Z={u:V(('core',u)) for u in range(self.n)}
        F.extend(CardEnc.atleast(list(Z.values()),bound=mincore,vpool=self.pool,encoding=EncType.seqcounter).clauses)
        Q=collections.defaultdict(list)
        for e in sorted(E|self.dynamic.keys()):
            u,v=e
            b=V(('core-edge',e));Q[u].append(b);Q[v].append(b)
            for w in (u,v):F.append([-b,Z[w]])
            L=self.dynamic.get(e)
            if L:F.append([-b,*L])
        for u,A in Q.items():
            if len(A)<9:F.append([-Z[u]])
            else:F.extend([-Z[u],*p] for p in CardEnc.atleast(A,bound=9,vpool=self.pool,encoding=EncType.seqcounter).clauses)
        for u in set(Z)-Q.keys():F.append([-Z[u]])
        return F
    def palette(self,c):
        if any(c[u]==c[v] for P in self.base for u,v in P):return None
        return sorted({z for (u,v),L in self.dynamic.items() if c[u]==c[v] for z in L})
    def graph(self,W):
        P=[E.copy() for E in self.base]
        for z in W:
            if z in self.opts:
                j,E=self.opts[z];P[j]|=E
        assert not(P[0]&P[1]);return P

def main():
    p=argparse.ArgumentParser();p.add_argument('roots',nargs='+');p.add_argument('--out',required=True,type=Path)
    p.add_argument('--seconds',type=int,default=280);p.add_argument('--seed',type=int,default=185155);p.add_argument('--preserve-nine',action='store_true')
    a=p.parse_args();D=a.out;D.mkdir(exist_ok=True,parents=True);T=time.monotonic()+a.seconds;r=random.Random(a.seed)
    S=collections.Counter();roots=[];best=None
    for f in a.roots:
        z=json.loads(Path(f).read_text());n=z['n'];P=[{tuple(e) for e in z[f'edges_part{k}']} for k in (1,2)]
        assert not(P[0]&P[1]) and all(nx.check_planarity(nx.Graph(sorted(W)))[0] for W in P)
        b,c,*_=solve(n,P[0]|P[1],9,4);assert b=='SAT'
        B=[disk_candidates(n,E,r,660) for E in P]
        lock=set();w=None
        if a.preserve_nine:
            w=z.get('vertex_weights')
            if not w:
                offset=int(z.get('guest_bank',5))-5
                U=range(offset,offset+11)
                key={edge(u,v) for u,v in itertools.combinations(U,2) if v-offset>=5 or v-u in (1,4)}
                if key<=P[0]|P[1]:lock=key
            if not (w or lock):continue
        roots.append((f,n,P,c,B,lock,w))
    assert roots
    archive=[[] for _ in roots]
    def save(state):
        (D/'status.json').write_text(json.dumps(dict(state=state,stats=dict(S),best=best)))
    def rec(n,P,c,name,src,score):
        assert not(P[0]&P[1]) and all(nx.check_planarity(nx.Graph(sorted(U)))[0] for U in P)
        if c:assert all(c[u]!=c[v] for U in P for u,v in U)
        return dict(n=n,edges_part1=sorted(P[0]),edges_part2=sorted(P[1]),source=src,score=score,**{name:c})
    while time.monotonic()<T-1:
        i=r.randrange(len(roots));f,n,P,c,B,lock,weight=roots[i]
        h=r.choice((21,min(n,35),max(21,n-4)));Z=deck(P,B,r,c);M=Master(n,P,Z,h,lock,weight);K=set()
        S['disk-families']+=1;S['max-disks']=max(S['max-disks'],len(Z));S['max-options']=max(S['max-options'],len(M.opts))
        until=min(T,time.monotonic()+12.5)
        with Solver(name='cadical195',bootstrap_with=M.F) as master:
            for col in [c,*archive[i]]:
                R=M.palette(col)
                if R is not None and tuple(R) not in K:K.add(tuple(R));master.add_clause(R);S['seeded-palette-cuts']+=1
            while time.monotonic()<until-.55:
                master.conf_budget(11000);b=master.solve_limited()
                if b is None:S['master-unknown']+=1;continue
                if not b:S['finite-deck-closed']+=1;break
                Q=M.graph({x for x in master.get_model() if x>0});E=Q[0]|Q[1]
                task=nine_core_size(adj(n,E));assert task>=h
                S['literal-designs']+=1
                b,x,*_=solve(n,E,9,min(1,max(.1,T-time.monotonic()-.3)));S['nine-'+b]+=1
                if b=='UNKNOWN':
                    b,x,*_=solve(n,E,9,min(6,max(.1,T-time.monotonic()-.3)));S['priority-nine-'+b]+=1
                    if b=='UNKNOWN':
                        (D/'pocket-review.json').write_text(json.dumps(rec(n,Q,None,'colouring9',f,task)));save('priority-review');return
                if b=='UNSAT':
                    v,w,*_=solve(n,E,10,min(5,max(.07,T-time.monotonic()-.2)))
                    (D/('pocket-reserve.json' if v=='SAT' else 'pocket-needs-upper.json')).write_text(json.dumps(rec(n,Q,w,'colouring10',f,task)));save('literal-candidate');return
                score=(task,len(E)-6*n, len(E-(P[0]|P[1])))
                if best is None or score>tuple(best):
                    best=list(score)
                    q=rec(n,Q,x,'colouring9',f,score)
                    q['fixed_pages']=[sorted(U) for U in M.base];q['pockets']=[(j,U,sorted(I)) for j,U,I in Z]
                    q['retained_nine_edges']=sorted(lock);q['retained_weight']=weight
                    (D/'best-literal.json').write_text(json.dumps(q))
                R=M.palette(x);assert R is not None and tuple(R) not in K
                K.add(tuple(R));master.add_clause(R);S['learned-palette-cuts']+=1
                if x not in archive[i]:archive[i].append(x);archive[i]=archive[i][-70:]
                if S['literal-designs']%36==0:save('working')
        save('working')
    save('bounded');print(dict(S),flush=True)
if __name__=='__main__':main()
