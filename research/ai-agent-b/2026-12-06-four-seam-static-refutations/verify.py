#!/usr/bin/env python3
"""Reconstruct four static near-saturation CNFs and verify fresh ordinary proofs."""
import argparse,collections,itertools as it,json,subprocess,tempfile
from pathlib import Path
import networkx as nx
from pysat.card import CardEnc,EncType
from pysat.solvers import Solver

def edge(u,v):return (u,v) if u<v else (v,u)
def graph(n,E):
 G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(E);return G

def options(n,E,S):
    G=graph(n,E);S=set(S);assert len(S)==4
    sides=list(nx.connected_components(G.subgraph(set(G)-S)))
    if len(sides)<2:return None
    F={e for e in E if set(e)<=S}
    if len(F)>4:return None
    opts=[]
    if len(F)<4 or len(sides)!=2:return opts
    for W in it.combinations(sorted(S),3):
        Q=set(it.combinations(W,2))
        if not Q<=F:continue
        [(a,b)]=F-Q
        nbr=set(G[a])&set(G[b])
        h=next(iter(S-set(W)))
        for x,y in it.product(sorted(nbr&sides[0]),sorted(nbr&sides[1])):
            C={edge(a,x),edge(b,x),edge(a,y),edge(b,y)}
            for j in (0,1):
                if len(set(G[h])&sides[j])<3:continue
                forced={edge(h,v) for v in set(G[h])&sides[1-j]}
                A0=[U|({h} if k==j else set()) for k,U in enumerate(sides)]
                if any(not (set(G[a0])&set(G[b0])&U) for a0,b0 in Q for U in A0):continue
                opts.append(dict(triangle=sorted(Q),terminal_vertices=W,seam=(a,b),quad=sorted(C),
                                 fourth_attachments=sorted(forced),triangulated_sides=[sorted(U) for U in A0]))
    return opts

def setup(n,E,S):
    # m=2(3n-6)-1. Page zero is triangulated; page one has the unique quad.
    U=sorted(E);I={e:i+1 for i,e in enumerate(U)};top=len(U);M=3*n-6
    assert n>=6 and len(E)==2*M-1
    C=[];slots={};Q=collections.defaultdict(list);faces={}
    def fresh():
        nonlocal top
        top+=1;return top
    def card(V,k,lo=False,gate=None):
        nonlocal top
        if lo and k>len(V):C.append([] if gate is None else [-gate]);return
        if lo and k<=0 or not lo and k>=len(V):return
        K=(CardEnc.atleast if lo else CardEnc.atmost)(lits=V,bound=k,top_id=top,encoding=EncType.seqcounter)
        C.extend(K.clauses);top=max(top,K.nv)
    W=list(I.values());card(W,M);card(W,M,True)
    for t in it.combinations(range(n),3):
        P=tuple(it.combinations(t,2))
        if not all(e in I for e in P):continue
        x=fresh();faces[t]=x;a,b,c=(I[e] for e in P)
        C.extend([[-x,-a,b],[-x,a,-b],[-x,-a,c],[-x,a,-c]])
        for e in P:Q[e].append(x)
    for e,i in I.items():
        x=fresh();slots[e]=x;C.append([-x,-i])
        W=Q[e]+[x];card(W,2);card(W,2,True)
    g=list(slots.values());card(g,4);card(g,4,True)
    for v in range(n):
        W=[i for e,i in I.items() if v in e]
        card(W,3,True);card([-i for i in W],2,True)
    O=options(n,E,S)
    if O is not None:
        W=[]
        for a in O:
            g=fresh();W.append(g)
            for e in a['triangle']:C.append([-g,I[e]])
            C.append([-g,-I[a['seam']]])
            for e in a['quad']:C.append([-g,slots[e]])
            for e in a['fourth_attachments']:C.append([-g,-I[e]])
            Z=set(a['terminal_vertices'])
            C.append([-g,-faces[tuple(sorted(Z))]])
            for side in a['triangulated_sides']:
                X=set(side);N=X|Z
                U0=[i for e,i in I.items() if set(e)<=N]
                cap=3*len(N)-6
                card(U0,cap,gate=g);card(U0,cap,True,g)
                for e in a['triangle']:
                    J=[faces[tuple(sorted((*e,u)))] for u in X if tuple(sorted((*e,u))) in faces]
                    C.append([-g,*J])
        C.append(W)
    return I,C,top,O

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--drat-trim',type=Path,required=True);a=p.parse_args()
    rows=json.loads(Path(__file__).with_name('cases.json').read_text())
    assert len(rows)==4 and all(x['state']=='closed' and not x['cuts'] for x in rows)
    with tempfile.TemporaryDirectory() as q:
       F=Path(q)/'scope.cnf';P=Path(q)/'scope.drat'
       for i,x in enumerate(rows):
           n=x['n'];E=set(map(tuple,x['edges']));S=x['seam']
           assert n==23 and len(E)==len(x['edges'])==125 and all(0<=u<v<n for u,v in E)
           assert len(set(S))==4 and len(list(nx.connected_components(graph(n,E).subgraph(set(range(n))-set(S)))))==2
           _,C,k,O=setup(n,E,S)
           assert O is not None
           with F.open('w') as f:
              f.write(f'p cnf {k} {len(C)}\n')
              for L in C:f.write(' '.join(map(str,L))+' 0\n')
           with Solver(name='g4',bootstrap_with=C,with_proof=True) as z:
              assert z.solve() is False
              proof=z.get_proof()
           if not proof or proof[-1].strip()!='0':proof.append('0')
           P.write_text('\n'.join(proof)+'\n')
           r=subprocess.run([str(a.drat_trim.resolve()),str(F),str(P)],capture_output=True,text=True,timeout=65)
           assert 's VERIFIED' in r.stdout+r.stderr,r.stdout+r.stderr
           print(i,x['source'],len(O),len(C),'s VERIFIED',flush=True)
if __name__=='__main__':main()
