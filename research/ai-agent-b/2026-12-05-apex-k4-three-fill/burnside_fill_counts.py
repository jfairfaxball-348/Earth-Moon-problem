"""Independent fill-orbit counts via bank-cycle conjugacy and Burnside."""
import argparse,collections,itertools as it,json,math,time
from pathlib import Path
import networkx as nx
def collapse(G):
    classes={}
    for u in sorted(G):classes.setdefault(frozenset([u,*G[u]]),[]).append(u)
    B=list(classes.values());D={u:i for i,L in enumerate(B) for u in L}
    Q=nx.Graph();Q.add_nodes_from(range(len(B)));Q.add_edges_from((D[u],D[v]) for u,v in G.edges if D[u]!=D[v])
    # A pair of equal closed neighbourhoods are adjacent and
    # have identical neighbours outside their class.
    return Q,B


def dump(f,x):Path(f).write_text(json.dumps(x,indent=2)+'\n')


def part(n,lo=1):
    if n==0:yield ()
    for p in range(lo,n+1):
        for q in part(n-p,p):yield p,*q

def cycle_rep(W):
    m=sum(W);P=[None]*m;i=0
    for a in W:
        for j in range(a):P[i+j]=i+(j+1)%a
        i+=a
    return tuple(P)

def permutations_by_cycle(H,B,vertices):
    W=list(map(len,B));V=range(len(B));N=sum(W);nx.set_node_attributes(H,dict(enumerate(W)),'size')
    for phi in nx.algorithms.isomorphism.GraphMatcher(H,H,node_match=lambda a,b:a['size']==b['size']).isomorphisms_iter():
        C=[];seen=set()
        for u in V:
            if u in seen:continue
            J=[];v=u
            while v not in seen:seen.add(v);J.append(v);v=phi[v]
            assert v==u;C.append(J)
        D=[]
        for J in C:
            w=W[J[0]];data=[]
            for t in part(w):
                mult=math.factorial(w)**len(J)
                for a,k in collections.Counter(t).items():mult//=a**k*math.factorial(k)
                data.append((cycle_rep(t),mult))
            D.append(data)
        for record in it.product(*D):
            P=[None]*N;wt=1
            for J,(g,mult) in zip(C,record):
                wt*=mult
                for i,j in zip(J,J[1:]):
                    for u,v in zip(B[i],B[j]):P[u]=v
                for i,p in enumerate(g):P[B[J[-1]][i]]=B[J[0]][p]
            yield P,wt

def counts(G):
    n=len(G);H,B=collapse(G);V=list(range(n));U=list(it.combinations(V,2));J={e:i for i,e in enumerate(U)}
    T=collections.Counter();ord0=0;items=0
    X={tuple(sorted(e)) for e in G.edges}
    for P,wt in permutations_by_cycle(H,B,V):
        F=collections.Counter();fixed_E=0;seen=set()
        W=[J[tuple(sorted((P[u],P[v])))] for u,v in U]
        for i in range(len(U)):
            if i in seen:continue
            q=i;k=0
            while q not in seen:seen.add(q);k+=1;q=W[q]
            assert q==i
            if k<=3:F[k]+=1
            if k==1 and U[i] in X:fixed_E+=1
        a,b,c=(F[i] for i in (1,2,3));A=math.comb(a,2)+b;ord0+=wt;items+=1
        T['distinct_pair']+=wt*A
        T['equal_missing']+=wt*(a-fixed_E)
        T['three_blue']+=wt*(math.comb(a,3)+a*b+c)
        T['one_red_two_blue']+=wt*(a*A-fixed_E*(a-1))
    assert all(v%ord0==0 for v in T.values())
    return {'automorphisms':ord0,'monodromy_profiles':items,**{k:v//ord0 for k,v in T.items()}}
def main():
 p=argparse.ArgumentParser();p.add_argument('inputs',nargs='+');p.add_argument('--out',required=True);a=p.parse_args()
 R=[]
 for f in a.inputs:
    h=json.load(open(f));G=nx.Graph();G.add_nodes_from(range(h['n']));G.add_edges_from(h['edges'])
    z=counts(G);print(f,z,flush=True);R.append({'input':f,**z})
    Path(a.out).write_text(json.dumps(R,indent=2)+'\n')
if __name__=='__main__':main()
