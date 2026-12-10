"""Independent replay of the real-overlap variants of Agent A's rim circuit."""
import json
from pathlib import Path
from itertools import combinations
import networkx as nx

def e(a,b):return tuple(sorted((a,b)))
def edges(R):return {e(*f)for f in R}
def cap_accepts(P,rim,word):
    private={v for f in P for v in f}-set(rim)
    palette=[('c',k)for k in range(9)]
    G=nx.Graph()
    G.add_nodes_from(private)
    G.add_nodes_from(palette)
    for a in private:
        seen={word[v]for v in rim if e(a,v)in P}
        G.add_edges_from((a,('c',k))for k in range(9)if k not in seen)
    M=nx.algorithms.bipartite.maximum_matching(G,top_nodes=private)
    return all(a in M for a in private)
def verify(D):
    rim=D['rim'];n=D['n']
    E=edges(D['edges']);A,B,U=map(edges,D['rank_sources'])
    assert E==A|B|U and len(set(rim))==5
    scopes=[{u for f in P for u in f} for P in (A,B,U)]
    C={e(u,rim[(i+1)%5])for i,u in enumerate(rim)}
    for P,S,k in zip((A,B,U),scopes,(8,8,6)):
        assert {f for f in P if set(f)<=set(rim)}==C
        C0=S-set(rim)
        assert len(C0)==k and set(combinations(sorted(C0),2))<=P
    assert U==C|set(combinations(sorted(scopes[-1]-set(rim)),2))|{e(a,b)for a in rim for b in scopes[-1]-set(rim)}
    left=[];right=[]
    for i,u in enumerate(rim):
        word={u:0}|{rim[(i+j)%5]:1+j%2 for j in range(1,5)}
        if cap_accepts(A,rim,word):left.append(i)
        if cap_accepts(B,rim,word):right.append(i)
    assert len(left)==len(right)==2 and not set(left)&set(right)
    W=D['word10'];assert len(W)==n and max(W)==9 and all(W[a]!=W[b]for a,b in E)
    assert max(map(len,nx.find_cliques(nx.Graph(E))))==8
    if D['role']=='triple-hinge':
        assert len(E)==6*n-12
        S=set.intersection(*scopes);assert len(S)==6 and set(rim)<S
        u=next(iter(S-set(rim)))
        W0={f for f in E if set(f)<=S}
        assert W0==C|{e(u,v)for v in rim}
        for d in (A,B,U):assert {a for a in S if any(a in f for f in d)}==S
        old=sorted(W0)
        def rank(L):
            G=nx.Graph();G.add_nodes_from(S);G.add_edges_from(L)
            return len(L)-len(S)+nx.number_connected_components(G)
        for z in range(1<<len(old)):
            P=[L for i,L in enumerate(old)if z>>i&1]
            Q=W0-set(P)
            assert min(rank(P),rank(Q))<2
    print(n,len(E),D['role'],'exact 10',left,right)
if __name__=='__main__':
    for D in json.loads(Path(__file__).with_name('targets.json').read_text()):verify(D)
