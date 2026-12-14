import itertools as I, collections
import networkx as nx

def edge(a,b):return tuple(sorted((a,b)))
e=edge
def clique(A):return set(I.combinations(sorted(A),2))
def cross(A,B):return {e(a,b)for a,b in I.product(A,B)}
def donor(k):
 B=[list(range(8*i,8*i+8))for i in range(k)];F=set().union(*(clique(z)for z in B));M=list(range(8*k))
 for l in range(k-1):
  r,a=B[l][2:4];s,b=B[l+1][:2];F-={edge(M[r],M[a]),edge(M[s],M[b])}
  F={edge(M[r]if u==M[s]else u,M[r]if v==M[s]else v)for u,v in F};M=[M[r]if x==M[s]else x for x in M];F.add(edge(M[a],M[b]))
 a,b=M[B[0][4]],M[B[-1][4]];F={edge(a if u==b else u,a if v==b else v)for u,v in F};M=[a if x==b else x for x in M]
 J={v:i for i,v in enumerate(sorted({u for z in F for u in z}))}
 return {edge(J[u],J[v])for u,v in F},J[a],[[J[M[v]]for v in R]for R in B],len(J)

F,v,B,n0=donor(5)
r,x=n0,n0+1
V=set(range(n0+2))
E=F|cross(range(n0),[r,x]);rv=e(r,v);vx=e(v,x)
assert (len(V),len(E),v)==(37,206,4)
def propagate(A,h):
    B=V-A-{v}
    if min(len(A),len(B))<2:return 'small'
    X=[{e for e in E if set(e)<=(A|{v}) or set(e)<=(B|{v})},E-{vx}]
    X[1-h].discard(rv)
    for i in range(100):
        O=[a.copy()for a in X]
        for j in (0,1):
            S=X[j]|{rv}
            adj=[set()for _ in V]
            for a,b in S:adj[a].add(b);adj[b].add(a)
            sides=[A|{v},B|{v}]if j==0 else [V]
            for W in sides:
                if any(len(adj[w]&W)<min(3,len(W)-1)for w in W):return 'degree'
            must=set()
            for W in sides:
                for w in W:
                    near=adj[w]&W
                    if len(near)==min(3,len(W)-1):
                        must|=cross([w],near)|clique(near)
            bad=set()
            for a,b in S:
                W=(A|{v} if a in A or b in A else B|{v})if j==0 else V
                common=adj[a]&adj[b]&W
                need=min(2,len(W)-2)
                if len(common)<need:bad.add((a,b))
                if ((a,b)==rv or (a,b) not in X[1-j]) and len(common)==need:
                    must|=cross([a,b],common)
            if rv in bad:return 'shared triangle'
            if not must<=S or must&bad:return 'forced link'
            X[j]-=bad
            X[1-j]-=must-{rv}
        if X[0]|X[1]!=E:return 'edge uncovered'
        if len(X[0])+int(h==1)<102 or len(X[1])+int(h==0)<105:return 'triangle cap'
        if X==O:break
    return X

def replay():
    S=set(range(n0))-{v}
    junctions=sorted({u for i in range(4) for u in B[i][2:4]+B[i+1][:2]}-{v})
    masks=set()
    for i in range(1,5):
        base=set().union(*(set(b)for b in B[:i]))&S
        for k in range(3):
            for flip in I.combinations(junctions,k):
                masks.add(frozenset((base^set(flip))|{r}))
    C=collections.Counter();opposite_ok=[];survive=[set(),set()]
    for A0 in masks:
        A=set(A0);W=V-A-{v}
        K={e for e in E if set(e)&A and set(e)&W}
        G=nx.Graph();G.add_nodes_from(V);G.add_edges_from(K|{rv})
        if not nx.check_planarity(G)[0]:continue
        opposite_ok.append(A0)
        for h in [0,1]:
            Q=propagate(A,h)
            C[h,'survives' if isinstance(Q,list) else Q]+=1
            if isinstance(Q,list):survive[h].add(A0)
    assert (len(masks),len(opposite_ok))==(316,153)
    assert C=={(0,'degree'):143,(1,'degree'):143,(0,'forced link'):2,(1,'forced link'):2,(0,'survives'):8,(1,'survives'):8}
    assert survive[0]==survive[1]
    print('surviving inlet-side orders away from the guard:',sorted(map(len,survive[0])))
    print(len(masks),len(opposite_ok),sorted(C.items()))
if __name__=='__main__':replay()
