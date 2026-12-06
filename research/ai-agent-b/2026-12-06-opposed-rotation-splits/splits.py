"""Construct adjacent vertex twins by independent rotation cuts on two pages."""
import argparse,collections,itertools,json,random,time
from pathlib import Path
import networkx as nx
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'2026-12-06-constructive-multiport-grafts'))
from tunnel import edge,adj,nine_core_size,solve as colour

def solve(n,E,k,s):
    u,v=colour(n,E,k,s)
    return u,v,None,None

def rotations(n,P):
    B=[]
    for U in P:
        G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(sorted(U))
        okay,R=nx.check_planarity(G);assert okay
        B.append([tuple(R.neighbors_cw_order(u)) for u in range(n)])
    return B

def arcs(W):
    m=len(W)
    if m<3:return []
    return [(frozenset(W[i:j+1]),frozenset(W[j:]+W[:i+1]),(W[i],W[j]))
            for i in range(m) for j in range(i+1,m)
            if 1<j-i<m-1]

def page_split(E,v,x,Q):
    A,B,_=Q
    return {e for e in E if v not in e}|{edge(v,u) for u in A}|{edge(x,u) for u in B}

def expose(n,P,R):
    d=[sum(len(Q[v]) for Q in R) for v in range(n)]
    opts={v:[arcs(Q[v]) for Q in R] for v in range(n) if d[v]>=12}
    return {v:Q for v,Q in opts.items() if all(Q)}

def colours(c,S):
    z=0
    for u in S:z|=1<<c[u]
    return z
def extend(c,N,v):
    L=colours(c,N[0]);R=colours(c,N[1]);full=(1<<9)-1
    A=full&~L;B=full&~R
    while A:
        q=A&-A;A^=q
        w=B&~q
        if w:
            z=list(c);z[v]=q.bit_length()-1;return z+[(w&-w).bit_length()-1]
    return None

def main():
    p=argparse.ArgumentParser();p.add_argument('roots',nargs='+');p.add_argument('--out',required=True,type=Path)
    p.add_argument('--seconds',type=int,default=210);p.add_argument('--seed',type=int,default=191136)
    a=p.parse_args();D=a.out;D.mkdir(exist_ok=True,parents=True);T=time.monotonic()+a.seconds;r=random.Random(a.seed)
    K=collections.Counter();orders=collections.Counter();best=None;seen=set();roots=[]
    for f in a.roots:
        z=json.loads(Path(f).read_text());n=z['n'];P=[{tuple(e) for e in z[f'edges_part{k}']} for k in (1,2)]
        R=rotations(n,P);c=z.get('colouring9');E=P[0]|P[1]
        if c is None:
            s,c,*_=solve(n,E,9,4);assert s=='SAT'
        assert all(c[u]!=c[v] for u,v in E)
        O=expose(n,P,R)
        if O:roots.append((f,n,P,R,[c],O,0))
    base_count=len(roots)
    def save(state):
        (D/'status.json').write_text(json.dumps(dict(state=state,stats=dict(K),orders=dict(orders),best=best)))
    def rec(n,P,c,name,f,v,Z,j,depth,score):
        assert not(P[0]&P[1])
        assert all(nx.check_planarity(nx.Graph(sorted(E)))[0] for E in P)
        if c:assert all(c[u]!=c[w] for E in P for u,w in E)
        return dict(n=n,edges_part1=sorted(P[0]),edges_part2=sorted(P[1]),source=f,split=v,depth=depth,
                    role_bounds=[list(u[2]) for u in Z],joining_page=j,score=score,**{name:c})
    while roots and time.monotonic()<T-1:
        f,n,P,R,portfolio,O,depth=r.choice(roots if r.random()<.42 else roots[:base_count])
        v=r.choice(list(O));S=O[v];R0=[];current=portfolio[-14:]
        for _ in range(9):
            C=[r.choice(V) for V in S]
            if r.getrandbits(1):A,B,Q=C[1];C[1]=(B,A,Q)
            L=C[0][0]|C[1][0];H=C[0][1]|C[1][1]
            if min(len(L),len(H))<8:continue
            hits=sum(extend(c,(L,H),v) is None for c in current)
            key=(n,v,L,H,len(P[0]),len(P[1]),f)
            if key in seen:continue
            R0.append((hits,min(len(L),len(H)),r.random(),C,L,H,key))
        if not R0:continue
        h,c0,_,Z,L,H,key=max(R0,key=lambda w:w[:3]);seen.add(key)
        if len(seen)>90000:seen.clear()
        Q=[page_split(P[i],v,n,Z[i]) for i in (0,1)];j=r.randrange(2);Q[j].add((v,n))
        E=Q[0]|Q[1];q=nine_core_size(adj(n+1,E))
        K['literal-splits']+=1;orders[n+1]+=1
        if q<21:K['core-too-small']+=1;continue
        c=next((x for b in reversed(current) if (x:=extend(b,(L,H),v)) is not None),None)
        if c is None:
            K['all-given-palettes-blocked']+=1
            b,c,*_=solve(n+1,E,9,min(.55,max(.07,T-time.monotonic()-.3)))
            K['nine-'+b]+=1
            if b=='UNKNOWN':
                b,c,*_=solve(n+1,E,9,min(4,max(.12,T-time.monotonic()-.3)));K['priority-nine-'+b]+=1
                if b=='UNKNOWN':
                    (D/'split-review.json').write_text(json.dumps(rec(n+1,Q,None,'colouring9',f,v,Z,j,depth+1,q)));save('priority-review');return
            if b=='UNSAT':
                t,w,*_=solve(n+1,E,10,min(4,max(.1,T-time.monotonic()-.2)))
                (D/('split-reserve.json' if t=='SAT' else 'split-needs-upper.json')).write_text(json.dumps(rec(n+1,Q,w,'colouring10',f,v,Z,j,depth+1,q)))
                save('literal-candidate');return
            b25=(1<<9)-1
            for u in L|H:b25&=~(1<<c[u])
            if b25:
                c1=c[:-1];c1[v]=(b25&-b25).bit_length()-1
                if c1 not in portfolio:portfolio.append(c1);portfolio[:]=portfolio[-28:]
        else:K['literal-palette-extension']+=1
        assert all(c[u]!=c[w] for u,w in E)
        score=(q,h,min(len(L),len(H)),len(E)-6*(n+1))
        if best is None or score>tuple(best):
            best=list(score)
            (D/'best-literal.json').write_text(json.dumps(rec(n+1,Q,c,'colouring9',f,v,Z,j,depth+1,score)));save('working')
        if depth<3 and len(roots)<base_count+105 and (h>=3 or r.random()<.0009):
            R1=rotations(n+1,Q);O1=expose(n+1,Q,R1)
            if O1:roots.append((f,n+1,Q,R1,[c],O1,depth+1));K['new-split-seeds']+=1
        if K['literal-splits']%45==0:save('working')
    save('bounded');print(dict(K),dict(orders),best,flush=True)
if __name__=='__main__':main()
