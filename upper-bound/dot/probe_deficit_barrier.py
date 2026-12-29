"""Check the simplified all-order charge inequality on preexisting controls."""
import argparse,collections,networkx as nx
from bootstrap_repair import load,closure
def run(A,B):
    G=nx.compose(A,B);N={u:set(G[u]) for u in G};deg=dict(G.degree())
    count=collections.Counter();minmargin=10**10;worst=None
    for x in G:
        if deg[x]!=11:continue
        ns=sorted(N[x]);cache={}
        for i,a in enumerate(ns):
            for b in ns[i+1:]:
                if b in N[a]:continue
                D,_=closure(N,deg,[(a,b)],cache);P={a,b};U=set(G)-P-D
                # Single group degree in terminal quotient.
                dp=len((N[a]|N[b])&U)
                if dp<11:
                    count['port_low']+=1;continue
                C=sum(nx.number_connected_components(T.subgraph(D)) for T in (A,B))
                l=sum(deg[v]==11 for v in U)
                w=sum(len(N[v]&D) for v in U if deg[v]<=12)
                h=sum(deg[v]>=13 and bool(N[v]&D) for v in U)
                margin=l-3+6*(C-2)-w-h
                assert margin>=0,(x,a,b,margin,C,l,w,h)
                count['min11']+=1;count['connected_both']+=(C==2)
                if margin<minmargin:minmargin=margin;worst=(x,a,b,len(D),l,w,h,C)
    return count,minmargin,worst
if __name__=='__main__':
    import sys
    for path in sys.argv[1:]:
        print(path,*run(*load(path)),flush=True)
