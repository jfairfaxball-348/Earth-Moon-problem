"""Share a bank role off the first face and on the second, preserving both drawings."""
import argparse,collections,itertools,json,random,time
from pathlib import Path
import networkx as nx
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'2026-12-06-constructive-multiport-grafts'))
from tunnel import edge,adj,nine_core_size,solve as colour
from graft import patches,rotations,norm

def solve(n,E,k,t):
    a,b=colour(n,E,k,t)
    return a,b,None,None

def load(path):
    z=json.loads(Path(path).read_text());n=z['n'];P=[{tuple(e) for e in z[f'edges_part{i}']} for i in (1,2)]
    c=z.get('colouring9')
    if not c:
        b,c,*_=solve(n,P[0]|P[1],9,4);assert b=='SAT'
    assert not(P[0]&P[1]) and all(nx.check_planarity(nx.Graph(sorted(W)))[0] for W in P)
    return n,P,c,z

def connect(a,b,j,r,bank=None,limit=6000):
    deck=collections.defaultdict(list);inc=collections.defaultdict(list)
    R=list(range(len(a)));r.shuffle(R);fin=0
    for i,(W,E) in enumerate(b):
        for u in W:inc[u].append(i)
    for i in R:
        A,E=a[i]
        if bank is not None and bank in A:continue
        T=collections.Counter(t for u in A for t in inc[u])
        C=[t for t,k in T.items() if k>=3];r.shuffle(C)
        for t in C[:24]:
            B,F=b[t];S=sorted(set(A)&set(B))
            W=list(set(B)-set(A));r.shuffle(W)
            if bank is not None:W=[u for u in W if u==bank]
            if not W:continue
            for s in (3,4,5):
                if s>len(S):continue
                for _ in range(1+(len(S)>s)):
                    V=set(r.sample(S,s));x=r.choice(W)
                    P=tuple(u for u in B if u in V|{x});k=P.index(x);P=P[k:]+P[:k]
                    if r.random()<.5:P=(P[0],)+P[:0:-1]
                    Q=tuple(u for u in A if u in V)
                    ref={u:i for i,u in enumerate(P)}
                    shape=min(rotations(tuple(ref[u] for u in Q)))
                    deck[s,shape].append((P,A,B,E,F));fin+=1
                    if fin>=limit:return deck
    return deck

def main():
    p=argparse.ArgumentParser();p.add_argument('guest');p.add_argument('hosts',nargs='+')
    p.add_argument('--out',required=True,type=Path);p.add_argument('--seconds',type=int,default=250)
    p.add_argument('--seed',type=int,default=191657);a=p.parse_args()
    D=a.out;D.mkdir(exist_ok=True,parents=True);T=time.monotonic()+a.seconds;r=random.Random(a.seed)
    m,G,c0,b=load(a.guest);bank=b['isolated']
    assert not any(bank in e for e in G[0])
    O=connect(*[patches(m,Q,r,8,800) for Q in G],0,r,bank,4500)
    assert O
    roots=[];K=collections.Counter();orders=collections.Counter();best=None;seen=set()
    for f in a.hosts:
        n,P,c,z=load(f);A=connect(*[patches(n,Q,r,9,740) for Q in P],0,r,None,3900)
        U={k for k in A if k in O}
        if U:roots.append((f,n,P,c,A,sorted(U)));K[f'host-{n}-socket-choices']+=sum(map(len,A.values()))
    def save(st):
        (D/'status.json').write_text(json.dumps(dict(state=st,stats=dict(K),orders=dict(orders),best=best)))
    while roots and time.monotonic()<T-.65:
        f,n,P,c,A,keys=r.choice(roots);k=r.choice(keys)
        U,H0,H1,V0,V1=r.choice(A[k]);V,G0,G1,W0,W1=r.choice(O[k]);d=dict(zip(V,U));assert bank==V[0] and U[0] not in H0
        q=n
        for u in range(m):
            if u not in d:d[u]=q;q+=1
        R=[(P[j]-W)|{edge(d[u],d[v]) for u,v in G[j]-T0} for j,(W,T0) in enumerate(((V0,W0),(V1,W1)))]
        R[1]-=R[0];E=R[0]|R[1];key=(q,frozenset(E))
        if key in seen:continue
        seen.add(key);K['asymmetric-overlaps']+=1;orders[q]+=1
        if len(seen)>60000:seen.clear()
        h=nine_core_size(adj(q,E))
        if h<21:K['core-too-small']+=1;continue
        w=None
        if norm(c[u] for u in U)==norm(c0[v] for v in V):
            z={c0[v]:c[u] for u,v in zip(U,V)};free=[x for x in range(9) if x not in z.values()]
            w=list(c)+[-1]*(q-n)
            for u in range(m):
                if c0[u] not in z:z[c0[u]]=free.pop()
                w[d[u]]=z[c0[u]]
            K['literal-old-palette-extension']+=1
        def record(z,k0):
            assert all(nx.check_planarity(nx.Graph(sorted(Q)))[0] for Q in R) and not R[0]&R[1]
            if z:assert all(z[u]!=z[v] for u,v in E)
            return dict(n=q,edges_part1=sorted(R[0]),edges_part2=sorted(R[1]),host=f,guest=a.guest,nine_core=h,
                        host_ports=U,guest_ports=V,host_faces=[H0,H1],guest_faces=[G0,G1],host_deleted=[sorted(V0),sorted(V1)],
                        guest_deleted=[sorted(W0),sorted(W1)],**{k0:z})
        if w is None:
            b,w,*_=solve(q,E,9,min(.7,max(.08,T-time.monotonic()-.2)));K['nine-'+b]+=1
            if b=='UNKNOWN':
                b,w,*_=solve(q,E,9,min(4,max(.09,T-time.monotonic()-.12)))
                if b=='UNKNOWN':
                    (D/'asymmetric-review.json').write_text(json.dumps(record(None,'colouring9')));save('priority-review');return
            if b=='UNSAT':
                t,c1,*_=solve(q,E,10,min(4,max(.1,T-time.monotonic()-.2)))
                (D/('asymmetric-reserve.json' if t=='SAT' else 'asymmetric-needs-upper.json')).write_text(json.dumps(record(c1,'colouring10')))
                save('literal-candidate');return
        score=(h,len(U),len(E)-6*q)
        if best is None or score>tuple(best):
            best=list(score);(D/'best-literal.json').write_text(json.dumps(record(w,'colouring9')));save('working')
        if K['asymmetric-overlaps']%75==0:save('working')
    save('bounded');print(dict(K),dict(orders),best,flush=True)
if __name__=='__main__':main()
