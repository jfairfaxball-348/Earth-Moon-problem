"""Verify labelled two-page controls and their actual separated sockets."""
import json
from pathlib import Path
import networkx as nx
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'2026-12-06-constructive-isolated-bank-relays'))
from relay import adj,nine_core_size
d=Path(__file__).resolve().parent
g=json.loads((d.parent/'2026-12-06-compact-rim-connectivity'/'bank-control.json').read_text())
def pages(o):return [{tuple(e) for e in o[f'edges_part{j}']} for j in (1,2)]
def graph(n,E):
    G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(sorted(E));return G
def main():
    guest=pages(g)
    for z in [json.loads((d/'control.json').read_text())]:
        n=z['n'];m=z['host']['n'];P=pages(z);H=pages(z['host'])
        assert n==m+g['n'] and not(P[0]&P[1])
        for j,V in enumerate(P):
            assert nx.check_planarity(graph(n,V))[0]
            assert {e for e in V if e[1]<m}==H[j]
            assert {(u-m,v-m) for u,v in V if u>=m}==guest[j]
        X,Y=[{(u,v) for u,v in Q if u<m<=v} for Q in P]
        b=z['guest_bank'];assert b==m+g['isolated']
        assert {u for u,v in X if v==b}==set(z['socket_bank_page1'])
        assert {u for u,v in X if v!=b}==set(z['socket_annulus_page1'])
        assert {u for u,v in Y}==set(z['socket_annulus_page2'])
        for key,j in [('socket_bank_page1',0),('socket_annulus_page1',0),('socket_annulus_page2',1)]:
            base=graph(m,H[j]);ok,R=nx.check_planarity(base);assert ok
            seen=set();F=[]
            for u,v in R.edges():
                if (u,v) not in seen:F.append(set(R.traverse_face(u,v,seen)))
            assert set(z[key]) in F
        c=z['colouring9'];V=P[0]|P[1]
        assert len(c)==n and all(0<=x<9 for x in c) and all(c[u]!=c[v] for u,v in V)
        assert nine_core_size(adj(n,V))==z['nine_core']
        if n==22:assert set(range(5))<={u for u,v in X|Y}
        print('verified',n,len(V),'core',z['nine_core'],'contacts',len(X),len(Y))
if __name__=='__main__':main()
