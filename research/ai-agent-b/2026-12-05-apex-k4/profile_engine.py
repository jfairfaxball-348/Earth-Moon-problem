"""Search direct universal-clique joins of weighted K4-subdivision rims."""
import argparse,itertools as it,json,subprocess,time,glob
import networkx as nx
from collections import Counter,defaultdict
from pathlib import Path
def edge(u,v):return tuple(sorted((u,v)))
def gfrom(n,E):
    G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(E);return G
def dump(f,x):Path(f).write_text(json.dumps(x,indent=2)+"\n")
def expand(weights,E):
    B=[list(range(sum(weights[:i]),sum(weights[:i+1]))) for i in range(len(weights))]
    U={e for W in B for e in it.combinations(W,2)}
    U.update(edge(u,v) for i,j in E for u in B[i] for v in B[j])
    return sum(weights),U,B
K=list(it.combinations(range(4),2))
Y={e:i for i,e in enumerate(K)}
CYC=[tuple(Y[edge(v,w)] for v,w in zip(x,x[1:]+x[:1])) for k in (3,4)
     for x in (list(it.combinations(range(4),3)) if k==3 else [(0,1,2,3),(0,1,3,2),(0,2,1,3)])]
def interval(P,q):
    a=P[0];lo=hi=a
    for b,c in zip(P,P[1:]):
        if b+c>q:return None
        lo,hi=max(0,c-(q-a-b+hi)),min(c,a-lo)
    return lo,hi
def cost(p,f):
    R=[]
    for u,v in it.product((0,1),repeat=2):
        D={u:0}
        for i in range(1,len(p)):
            V=(v,) if i+1==len(p) else (0,1)
            D={y:min(c+y*(f(p[i]) if i+1<len(p) else 0)-x*y*p[i-1]*p[i] for x,c in D.items()) for y in V}
        R.append(D[v])
    return tuple(R)

def horizon(A,q):
    def advance(S):return {a:{(c,max(0,c-(q-a-b+h)),min(c,a-l)) for b,l,h in R for c in A if b+c<q} for a,R in S.items()}
    S={a:{(a,a,a)} for a in A}
    for steps in range(1,q+2):
        S=advance(S)
        if S==advance(S) and all(all((l,h)==(max(0,a+c-q),min(a,c)) for c,l,h in R) for a,R in S.items()):
            assert all(len(S[a])==len(A) for a in A)
            return steps
    raise ValueError('no proved stationary horizon')

def catalog(A,q,apex,lim,x,y):
    X=defaultdict(list)
    C=lambda w:w*(w-1)//2
    # Objective slacks for each selected rim vertex; add a
    # constant for an apex kept in the ordinary Euler test.
    costs=(lambda w:4*w,lambda w:6*w-C(w),lambda w:(6-apex)*w-C(w))
    for k in range(lim-1):
        for R in it.product(A,repeat=k):
            P=(x,*R,y)
            if any(u+v>=q for u,v in zip(P,P[1:])):continue
            if any(u+v+w<=q for u,v,w in zip(P,P[1:],P[2:])):continue
            H=interval(P,q)
            if H==(max(0,x+y-q),min(x,y)):continue
            key=(H,k==0)
            X[key].append((P,[cost(P,f) for f in costs],sum(R),k+1))
    return X

def penalty(W,tri,m):
    X=[mask for mask,verts in tri if verts&m==verts]
    if not X:return 0
    U=0
    for x in X:U|=x
    best=500;j=U
    while j:
        if all(j&t for t in X):best=min(best,sum(W[u]*W[v] for k,(u,v) in enumerate(K) if j>>k&1))
        j=(j-1)&U
    return best

def main():
    p=argparse.ArgumentParser();p.add_argument('--out',required=True);p.add_argument('--seconds',type=int,default=190);p.add_argument('--max-raw',type=int,default=50)
    p.add_argument('--binary',default='./palette_patterns');p.add_argument('--apex',type=int,nargs='*',default=[6,5,4,3,2,1]);p.add_argument('--known-glob',nargs='*',default=[]);a=p.parse_args()
    root=Path(a.out);root.mkdir(exist_ok=True);end=time.monotonic()+a.seconds
    stats=Counter();cases=[];raw=[];closed=[];memo={};aliases=[]
    def alias(H,label):
        k=(len(H),H.number_of_edges(),nx.weisfeiler_lehman_graph_hash(H))
        match=next((f for G,f in memo.get(k,[]) if nx.is_isomorphic(H,G)),None)
        if match is None:memo.setdefault(k,[]).append((H,label))
        return match
    for path in a.known_glob:
        for f in sorted(glob.glob(path)):
            h=json.load(open(f));alias(gfrom(h['n'],{tuple(e) for e in h['edges']}),f)
    def put(state):dump(str(root/'status.json'),{'state':state,'stats':dict(stats),'scopes':cases,'raw':raw,'closed_apexes':closed,'aliases':aliases})
    for apex in a.apex:
        q=9-apex;assert 1<=apex<=6
        A=tuple(range(1,q-1));lim=horizon(A,q);D={};C=lambda w:w*(w-1)//2
        for u,v in it.combinations_with_replacement(A,2):D[u,v]=catalog(A,q,apex,lim,u,v)
        for W in it.combinations_with_replacement(A,4):
            if time.monotonic()>end-1 or len(raw)>=a.max_raw:put('budget');return
            N=Counter();cases.append({'apex':apex,'weights':W,'horizon':lim,'stats':N})
            def inc(k):N[k]+=1;stats[k]+=1
            P=[D[W[u],W[v]] for u,v in K]
            if not all(P):inc('some_thread_vacuous');continue
            S=subprocess.check_output([a.binary,*map(str,W),str(q)],text=True).splitlines()
            B=[{key:sum(1<<t for t,x in enumerate(S) if key[0][0]<=int(x[j])<=key[0][1]) for key in X} for j,X in enumerate(P)]
            masks={}
            for m in range(0,16):
                weights=[W[j] for j in range(4) if m>>j&1];w=sum(weights)
                ss=[2*((m>>u)&1)+((m>>v)&1) for u,v in K]
                masks[m]=([4*w,6*w-sum(C(t) for t in weights),(6-apex)*w-sum(C(t) for t in weights)+6*apex-C(apex)],ss,w)
            maxes=[{k:[tuple(max(z[1][l][j] for z in V) for j in range(4)) for l in range(3)] for k,V in T.items()} for T in P]
            cached={}
            for Q in it.product(*(sorted(X) for X in P)):
                if time.monotonic()>end or len(raw)>=a.max_raw:put('budget');return
                v=B[0][Q[0]]
                for i in range(1,6):v&=B[i][Q[i]]
                inc('profiles')
                if v:inc('proper9');continue
                inc('non9_profiles')
                direct=tuple(q0[-1] for q0 in Q)
                if direct not in cached:
                    T=[];bad=False
                    for cy in CYC:
                        if len(cy)==3 and all(direct[i] for i in cy):
                            V=set(it.chain.from_iterable(K[j] for j in cy))
                            if sum(W[j] for j in V)+apex>8:bad=True;break
                            T.append((sum(1<<j for j in cy),sum(1<<j for j in V)))
                    cached[direct]=None if bad else {m:penalty(W,T,m) for m in masks}
                Pa=cached[direct]
                if Pa is None:inc('clique9_profiles');continue
                def dense(costs):
                    for m,(base,slots,w) in masks.items():
                        # Ignore possible small sets here. The only potentially
                        # violating chosen set has >=3 actual vertices; a witness
                        # with branch contribution >=3 is always legal.
                        base0=base[0]+Pa[m]
                        if w>=3 and base0+sum(U[0][j] for U,j in zip(costs,slots))<8:return True
                        if w>=3 and base[1]+sum(U[1][j] for U,j in zip(costs,slots))<12:return True
                        if w+apex>=3 and base[2]+sum(U[2][j] for U,j in zip(costs,slots))<12:return True
                    return False
                if dense([d[k] for d,k in zip(maxes,Q)]):inc('relaxed_density');continue
                inc('literal_profiles')
                for R in it.product(*(P[j][k] for j,k in enumerate(Q))):
                    if time.monotonic()>end or len(raw)>=a.max_raw:put('budget');return
                    inc('literal_paths')
                    if dense([t[1] for t in R]):inc('literal_density');continue
                    fail=False
                    for cy in CYC:
                        n0=sum(R[j][3] for j in cy)
                        if n0>=5 and n0%2:
                            w0=sum(R[j][2] for j in cy)+sum(W[i] for i in set(it.chain.from_iterable(K[j] for j in cy)))
                            if w0>q*(n0//2):fail=True;break
                    if fail:inc('apex_cycle');continue
                    weights=list(W);E=set();paths=[]
                    for (u,v),p0 in zip(K,R):
                        p0=p0[0];V=[u,*range(len(weights),len(weights)+len(p0)-2),v];weights.extend(p0[1:-1])
                        E.update(edge(i,j) for i,j in zip(V,V[1:]));paths.append(V)
                    if any(weights[u]+sum(weights[v if z==u else z] for z,v in E if u in (z,v))<=q for u in range(4)):
                        inc('reducible_branch');continue
                    inc('open_literal')
                    n,U,banks=expand(weights,E)
                    U.update((u,v) for v in range(n,n+apex) for u in range(v))
                    h={'n':n+apex,'edges':sorted(U),'banks':banks+[list(range(n,n+apex))],
                       'apex_size':apex,'paths':paths,'rim_weights':weights}
                    G=gfrom(h['n'],U);k9=next((C[:9] for C in nx.find_cliques(G) if len(C)>=9),None)
                    if k9 is not None:
                        inc('geometry_K9');h['literal_obstruction']={'kind':'K9','vertices':k9}
                        folder=root/'literal-exclusions';folder.mkdir(exist_ok=True)
                        dump(str(folder/f'{apex}-{stats["open_literal"]}.json'),h);continue
                    f=str(root/f'raw-{len(raw)}.json');alias0=alias(G,f)
                    if alias0:
                        inc('exact_alias')
                        A0=nx.algorithms.isomorphism.GraphMatcher(G, next(X for L in memo.values() for X,label in L if label==alias0))
                        assert A0.is_isomorphic()
                        aliases.append({'apex':apex,'weights':weights,'paths':paths,'match':alias0,'n':h['n'],'edge_count':len(U),'mapping':A0.mapping})
                        continue
                    dump(f,h);raw.append({'file':f,'apex':apex,'n':h['n'],'m':len(U)});inc('retained')
            put('running')
        closed.append(apex)
    put('finished')
if __name__=='__main__':main()
