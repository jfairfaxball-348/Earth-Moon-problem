"""Replay the finite heterogeneous-Fano obstructions and one-gap receipts."""
import itertools as I
import json, subprocess
from pathlib import Path
import networkx as nx

REF="54bfe725fe99928943fda81a8e7092a9a01bf9e5"
PATH="research/ai-agent-b/2026-12-09-couple-two-forks-on-the-same-nine-colour-donor/33-164.json"
BREF="ec6a801f9731c3ace60205f4bd7eaa9c2ea58caa"
BPATH="research/ai-agent-b/2026-12-09-route-a-shared-fork-through-a-rank-nine-donor/26-124-open.json"
LINES=[(0,1,3),(0,2,4),(0,5,6),(1,2,5),(1,4,6),(2,3,6),(3,4,5)]
LEFT=[(0,3),(0,6),(6,7)]
RIGHT=[(0,10),(0,13),(13,14)]

def gitjson(ref,path):
    return json.loads(subprocess.check_output(["git","show",ref+":"+path],text=True))
def edge(a,b): return tuple(sorted((a,b)))
def graph(n,F):
    G=nx.Graph()
    G.add_nodes_from(range(n)); G.add_edges_from(F)
    return G
def planar(n,F): return nx.check_planarity(graph(n,F))[0]
def wordgen(n,F):
    G=graph(n,F)
    C=max(nx.find_cliques(G),key=len)
    R=sorted(set(range(n))-set(C),key=lambda v:-G.degree(v))
    w=[-1]*n
    for j,v in enumerate(C): w[v]=j
    def rec(i,k):
        if i==len(R):
            yield tuple(w); return
        v=R[i]; bad={w[u] for u in G[v]}
        for c in range(min(k+1,9)):
            if c not in bad:
                w[v]=c
                yield from rec(i+1,max(k,c+1))
                w[v]=-1
    yield from rec(0,len(C))

def targets(P):
    F=P[0]|P[1]
    rows=[]
    for i,a in enumerate(LEFT):
        for j,b in enumerate(RIGHT):
            for flip in (False,True):
                M=list(range(17))
                for u,v in zip(a,b[::-1] if flip else b):
                    r,s=M[u],M[v]
                    M=[r if x==s else x for x in M]
                if any(M[u]==M[v] for u,v in F):
                    rows.append(("loop",None));continue
                A=[edge(M[u],M[v]) for u,v in LEFT+RIGHT]
                if any(u==v for u,v in A) or len(set(A))!=5:
                    rows.append(("collapsed",None));continue
                V=sorted(set(M)); rel={v:i for i,v in enumerate(V)}
                Q=[{edge(rel[M[u]],rel[M[v]]) for u,v in p} for p in P]
                U=Q[0]|Q[1];n=len(V)
                A=[edge(rel[u],rel[v]) for u,v in A]
                assert all(e not in U for e in A)
                rows.append(("genuine",(n,U,A,edge(rel[M[6]],rel[M[13]]))))
    from collections import Counter
    assert Counter(s for s,_ in rows)=={"loop":7,"collapsed":7,"genuine":4}
    result=[r for s,r in rows if s=="genuine"]
    assert [(n,len(E),max(map(len,nx.find_cliques(graph(n,E))))) for n,E,_,_ in result]==[(16,80,8),(16,79,8),(16,79,8),(15,78,9)]
    return result

# Seed: (page assignment of lexicographically ordered target edges, proper
# nine partitions, violating either OR, distinct six-occurrence masks,
# native chord/page options hitting bad words, uncovered bad words).
DATA={
101:("00000000101111011111011110101102011101111111110000010100010000110100000011110101",5088,216,9,4,82),
102:("01000000000111101111101101101110011111111111100000000010010201110011001000000111",5088,216,9,6,24),
111:("0100000101001011110100000011111110111011000011101101021001000110110011110101000",4320,360,11,7,36),
113:("0102001000110110000111011111111011110011111110000001000001000110111000000101010",2880,360,11,3,220),
120:("1100001000010110110100000111111111102011101000100000000011111111011011000000110",3600,360,11,4,108),
123:("1100001000001111111111010111011010102001001000100010000011111111011110100000110",3600,360,11,5,72),
203:("0100020000110100000010111011101011111111111110101001100011100011001000100000110",3840,240,10,10,8),
210:("010002101010110001001011011111111011111111110010011010100000100111001100000010",4320,1080,12,8,144),
211:("010001210000010010101110011111110111111111110010010000010000111011010000010010",4320,1080,12,7,404),
212:("010000100001011011111101111111101111011111120000001000000000110111000101010000",4320,720,12,3,540),
213:("010000101001111012011111111111111110001111110000011000000000110101010000011010",5400,1080,12,14,24),
220:("010011000000110011111111111111111110100111001010000001000012001011110000010010",4320,720,12,4,216)
}

def main():
    for a,t,b,u in I.product(range(8),repeat=4):
        if a+t+b+u!=7 or a+2*t>7: continue
        D=72-10*a-8*t-18*b-22*u
        assert D==2+2*t-8*b-12*u
        if b+u: assert D<0
        else: assert a==7 and t==0
    assert all(any(set(l)<=set(S) for l in LINES) for S in I.combinations(range(7),5))
    DD=[]
    for s in range(4,15):
        for d in I.combinations_with_replacement(range(1,5),s):
            if sum(d)==14 and sum(x*(x-1)//2 for x in d)==14: DD.append(d)
    assert DD==[(2,2,3,3,4),(1,1,2,2,4,4)]
    b=gitjson(BREF,BPATH)
    V={0,12,13,19,20,21,22,23,24,25}
    E={edge(*e) for p in b["pages"] for e in p if set(e)<=V}
    assert set(I.combinations(sorted(V),2))-E=={(0,19),(20,23),(21,22)}
    assert len(E)==42
    B=gitjson(REF,PATH)
    V=[0,12,13]+list(range(19,33));M={v:i for i,v in enumerate(V)}
    P=[{edge(M[u],M[v]) for u,v in p if u in M and v in M} for p in B["pages"]]
    assert list(map(len,P))==[42,40] and not P[0]&P[1]
    assert all(planar(17,p) for p in P)
    T=targets(P)
    for seed,(s,want,badwant,maskwant,optwant,unwant) in DATA.items():
        n,U,A,guard=T[(seed%100)//10]
        if seed>=200: U=U-{guard}
        assert len(s)==len(U) and s.count("2")==1
        F=[{e for e,c in zip(sorted(U),s) if c==str(i)} for i in range(2)]
        assert all(planar(n,p) for p in F)
        E=F[0]|F[1]; W=list(wordgen(n,E))
        masks=[sum((w[u]==w[v])<<i for i,(u,v) in enumerate(A)) for w in W]
        Bad=[w for w,m in zip(W,masks) if not(m&7 and m&56)]
        assert len(W)==want and len(Bad)==badwant and len(set(masks))==maskwant
        N=set(I.combinations(range(n),2))-E
        options=0;union=0
        for e in sorted(N-set(A)):
            u,v=e;h=sum((w[u]==w[v])<<i for i,w in enumerate(Bad))
            if not h:continue
            for p in F:
                if planar(n,p|{e}):options+=1;union|=h
        assert (options,len(Bad)-union.bit_count())==(optwant,unwant)
        B={e:sum((w[e[0]]==w[e[1]])<<i for i,w in enumerate(W)) for e in N}
        allmask=(1<<len(W))-1
        B={e:h for e,h in B.items() if h and h!=allmask}
        minimal=[]
        for a,b,c in I.combinations(B,3):
            x,y,z=B[a],B[b],B[c]
            if x|y|z==allmask and all(h!=allmask for h in (x|y,x|z,y|z)):
                minimal.append({a,b,c})
        assert len(minimal)==1 and minimal[0] in (set(A[:3]),set(A[3:]))
        print(seed,len(E),"edges;",len(W),"partitions;",len(Bad),"bad;",unwant,"unkillable;",minimal)
    print("PASS: mixture arithmetic, all-path degree census, kernel, folds, and 12 literal one-gap receipts.")

if __name__=="__main__":main()
