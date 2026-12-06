"""Construct genuine two-page graphs with interfaces of four or more ports."""
import argparse,collections,itertools,json,random,time
from pathlib import Path
import networkx as nx
from tunnel import edge,derive_faces,adj,nine_core_size,solve

def whole_faces(n,E):
    G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(sorted(E))
    okay,R=nx.check_planarity(G);assert okay
    S=set();F=[]
    for u,v in sorted(E):
        for a,b in ((u,v),(v,u)):
            if (a,b) not in S:F.append(tuple(R.traverse_face(a,b,S)))
    return F

def boundary(H):
    B=[e for e,m in H.items() if m==1]
    A=collections.defaultdict(list)
    for u,v in B:A[u].append(v);A[v].append(u)
    if not A or any(len(b)!=2 for b in A.values()):return None
    u=min(A);v=min(A[u]);C=[u];last=u
    while v!=u and v not in C:
        C.append(v);x,y=A[v];last,v=v,y if x==last else x
    if len(C)!=len(A) or v!=u:return None
    return tuple(C)

def patches(n,E,r,maxfaces,nsamples):
    F=whole_faces(n,E);B=[{edge(u,v) for u,v in zip(W,W[1:]+W[:1])} if len(set(W))==len(W) else set() for W in F]
    Q=collections.defaultdict(list)
    for i,H in enumerate(B):
        for e in H:Q[e].append(i)
    A=[{j for e in H for j in Q[e] if j!=i} for i,H in enumerate(B)]
    K={}
    for i,B0 in enumerate(B):
        if B0:K[(i,)]=(F[i],frozenset())
    choices=[i for i,B0 in enumerate(B) if B0]
    for _ in range(nsamples):
        i=r.choice(choices);seen={i};Y=collections.Counter(B[i]);V=set(F[i])
        for t in range(maxfaces-1):
            Z=[u for u in set.union(*(A[j] for j in seen))-seen if B[u]]
            r.shuffle(Z)
            for u in Z[:8]:
                S=V|set(F[u]);N=Y.copy();N.update(B[u])
                P=boundary(N)
                if not P or set(P)!=S:continue
                # Gluing disk plus simple face along one common edge
                # retains the disk, with no internal old vertices.
                I={e for e in B[u] if Y.get(e)==1}
                if len(I)!=1 or len(set(F[u])&V)!=2:continue
                key=tuple(sorted(seen|{u}))
                if key not in K:K[key]=(P,frozenset(e for e,c in N.items() if c==2))
                seen.add(u);V=S;Y=N;break
            else:break
    return list(K.values())

def rotations(A):
    for Q in (A,A[::-1]):
        for i in range(len(A)):yield Q[i:]+Q[:i]

def sockets(P,Q,U):
    L=tuple(u for u in P if u in U);R=tuple(u for u in Q if u in U)
    z=None;T=[]
    for A in rotations(L):
        D={u:i for i,u in enumerate(A)}
        key=min(rotations(tuple(D[u] for u in R)))
        if z is None or key<z:z=key;T=[A]
        elif key==z:T.append(A)
    return z,sorted(set(T))

def load(path):
    z=json.loads(Path(path).read_text());n=z['n'];c=z.get('colouring9')
    E=[{tuple(e) for e in z[f'edges_part{j}']} for j in (1,2)]
    assert not(E[0]&E[1])
    if c:assert all(c[u]!=c[v] for P in E for u,v in P)
    return n,E,c

def norm(A):
    D={};return tuple(D.setdefault(u,len(D)) for u in A)

def gather(paths,r,limit,stats):
    sources=[load(p) for p in paths];data=collections.defaultdict(list)
    for i,(n,E,c) in enumerate(sources):
        A,B=[patches(n,G,r,10,900) for G in E]
        r.shuffle(A);r.shuffle(B)
        I=collections.defaultdict(list)
        for k,(P,D) in enumerate(B):
            for u in P:I[u].append(k)
        saved=0
        for P,D in A:
            C=collections.Counter(v for u in P for v in I[u])
            L=[k for k,m in C.items() if m>=4]
            r.shuffle(L)
            for k in L[:18]:
                Q,F=B[k];S=tuple(sorted(set(P)&set(Q)))
                G0=E[0]-D;G1=E[1]-F
                A0=adj(n,G0|G1)
                q=nine_core_size(A0)
                # It is a search heuristic, not an exclusion: keep some
                # pieces even if they will acquire their core after gluing.
                if min(len(D),len(F))>=5 and not q and r.random()<.8:continue
                ns=list(range(4,min(7,len(S))+1));r.shuffle(ns)
                for k0 in ns[:2]:
                    u=r.sample(S,k0);key,orders=sockets(P,Q,set(u));A0=r.choice(orders)
                    data[k0,key].append((i,A0,G0,G1,q,len(D)+len(F),(P,Q)))
                    saved+=1
                if saved>=limit:break
            if saved>=limit:break
        stats[f'openings-{n}']+=saved
    return sources,data

def glue(A,B,src):
    i,P,G,H,q,k,_=A;j,Q,L,M,r,l,_=B;n,_,a=src[i];m,_,b=src[j]
    S=dict(zip(Q,P));new=n
    for u in range(m):
        if u not in S:S[u]=new;new+=1
    X=G|{edge(S[u],S[v]) for u,v in L}
    Y=H|{edge(S[u],S[v]) for u,v in M}
    Y=Y-X
    C=None
    if a and b and norm(a[u] for u in P)==norm(b[u] for u in Q):
        d={b[u]:a[S[u]] for u in Q};free=[z for z in range(9) if z not in d.values()]
        c=list(a)+[-1]*(new-n)
        for u in range(m):
            if b[u] not in d:d[b[u]]=free.pop()
            c[S[u]]=d[b[u]]
        assert all(c[u]!=c[v] for u,v in X|Y);C=c
    return new,X,Y,C

def main():
    p=argparse.ArgumentParser();p.add_argument('sources',nargs='+');p.add_argument('--out',required=True,type=Path)
    p.add_argument('--seconds',type=int,default=220);p.add_argument('--seed',type=int,default=182517);p.add_argument('--limit',type=int,default=2100)
    a=p.parse_args();D=a.out;D.mkdir(exist_ok=True,parents=True);r=random.Random(a.seed);T=time.monotonic()+a.seconds
    K=collections.Counter();orders=collections.Counter();best=None;bestscore=None;seen=set()
    src,data=gather(a.sources,r,a.limit,K)
    bucket=[(key,A) for key,A in data.items() if len(A)>1]
    def save(st):
        (D/'status.json').write_text(json.dumps(dict(state=st,stats=dict(K),orders=dict(orders),best=bestscore)))
    def record(A,B,n,X,Y,c,h,state):
        assert not(X&Y) and all(nx.check_planarity(nx.Graph(sorted(Q)))[0] for Q in (X,Y))
        if c:assert all(c[u]!=c[v] for u,v in X|Y)
        i,P,G,H,_,_,left_faces=A;j,Q,L,M,_,_,right_faces=B
        left_drop=[sorted(W-F) for W,F in zip(src[i][1],(G,H))]
        right_drop=[sorted(W-F) for W,F in zip(src[j][1],(L,M))]
        z=dict(n=n,edges_part1=sorted(X),edges_part2=sorted(Y),nine_core=h,state=state,
               left_source=a.sources[i],right_source=a.sources[j],left_ports=P,right_ports=Q,
               left_boundaries=left_faces,right_boundaries=right_faces,left_deleted=left_drop,right_deleted=right_drop)
        if c:z['colouring9' if state=='proper9' else 'colouring10']=c
        return z
    save('searching')
    while bucket and time.monotonic()<T-1:
        key,L=r.choice(bucket);A,B=r.sample(L,2)
        if A[0]==B[0] and r.random()<.64:continue
        n,X,Y,c=glue(A,B,src);U=X|Y;G=(n,frozenset(U))
        if G in seen:K['known_union']+=1;continue
        seen.add(G)
        if len(seen)>45000:seen.clear()
        q=nine_core_size(adj(n,U));K['literal_grafts']+=1;orders[n]+=1;K[f'ports-{key[0]}']+=1
        if q<21:K['core-too-short']+=1;continue
        if c is None:
            K['original_palettes_disagree']+=1
            b,c=solve(n,U,9,min(.45,max(.04,T-time.monotonic()-.4)))
            K['nine-'+b]+=1
            if b!='SAT':
                K['planar_candidate_checks']+=1
                if b=='UNKNOWN':
                    b,c=solve(n,U,9,min(4,max(.08,T-time.monotonic()-.2)))
                    K['priority-recheck-'+b]+=1
                    if b=='SAT':continue
                    if b=='UNKNOWN':
                        (D/'graft-review.json').write_text(json.dumps(record(A,B,n,X,Y,None,q,'nine-unknown')))
                        save('needs-priority-recheck');return
                s,t=solve(n,U,10,min(6,max(.2,T-time.monotonic()-.2)))
                z=record(A,B,n,X,Y,t,q,'needs-independent-certificate')
                (D/('graft-reserve.json' if s=='SAT' else 'graft-needs-upper.json')).write_text(json.dumps(z))
                save('literal-candidate');return
        score=(q,key[0],int(A[0]!=B[0]),len(U)-5*n)
        if bestscore is None or score>bestscore:
            bestscore=score;best=record(A,B,n,X,Y,c,q,'proper9')
            (D/'best-literal.json').write_text(json.dumps(best))
        if K['literal_grafts']%50==0:save('searching')
    save('bounded');print(dict(K),dict(orders),bestscore,flush=True)
if __name__=='__main__':main()
