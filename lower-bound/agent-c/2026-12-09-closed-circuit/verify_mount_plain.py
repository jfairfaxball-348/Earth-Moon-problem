"""Check the native 106/601 extension and all 2340 port modes.
Python 3.10+ and networkx. No encoded data or external solver.
Optionally verify two saved witness tables instead of regenerating them.
"""
import argparse
import json
import random
from itertools import combinations, product
from pathlib import Path
import networkx as nx

HERE = Path(__file__).resolve().parent

def check(cert, saved=None):
    n = cert['n']
    assert n == 106
    ports = list(map(tuple, cert['ports']))
    assert ports == [(3,18),(55,56),(57,58),(68,69),(70,71),(75,76),(77,78),(88,89),(90,91),(15,18),(24,18),(96,104),(97,105)]
    def rotation(R):
        assert len(R)==n
        D={(u,v) for u,row in enumerate(R) for v in row}
        assert len(D)==sum(map(len,R))
        assert all(0<=v<n and u!=v and (v,u) in D for u,v in D)
        E={tuple(sorted(e)) for e in D}
        g=nx.Graph(); g.add_nodes_from(range(n)); g.add_edges_from(E)
        assert nx.is_connected(g)
        faces=[]
        while D:
            u,v=start=min(D); face=[]
            while True:
                D.remove((u,v)); face.append(u)
                u,v=v,R[v][(R[v].index(u)+1)%len(R[v])]
                if (u,v)==start:break
            faces.append(face)
        assert n-len(E)+len(faces)==2
        return E,faces
    old=[rotation(r) for r in cert['base_rot']]
    new=[rotation(r) for r in cert['rot']]
    E=[p[0] for p in old]; P=[p[0] for p in new]
    F=E[0]|E[1]; G=P[0]|P[1]
    assert list(map(len,E))==[279,295] and not E[0]&E[1]
    assert list(map(len,P))==[297,304] and not P[0]&P[1]
    assert all(E[i]<=P[i] for i in range(2))
    added={(i,tuple(e)) for i,e in cert['added']}
    assert added=={(i,e) for i in range(2) for e in P[i]-E[i]}
    assert len(added)==27 and not any(e in ports for _,e in added)
    def proper(w,H):
        return len(w)==n and all(isinstance(c,int) and 0<=c<9 for c in w) and all(w[u]!=w[v] for u,v in H)
    assert proper(cert['word'],G)
    C=[{tuple(sorted(e)) for face in faces for e in combinations(set(face),2)}-F for _,faces in old]
    assert list(map(len,C))==[30,13]
    C=C[0]|C[1]
    assert len(C)==42 and C&set(ports)=={(3,18)}
    assert proper(cert['cofacial_word'],F|C)
    S=C-set(ports)
    assert len(S)==41
    def quotient(H,cond):
        parent=list(range(n))
        def root(v):
            while parent[v]!=v:v=parent[v]
            return v
        for i,b in cond.items():
            if b:
                u,v=ports[i]; parent[root(v)]=root(u)
        adj={v:set() for v in sorted(set(map(root,range(n))))}
        for u,v in H|{ports[i] for i,b in cond.items() if not b}:
            a,b=root(u),root(v)
            if a==b:return root,None
            adj[a].add(b);adj[b].add(a)
        return root,adj
    # False clauses: explicit loop or K10 in the colour quotient.
    proofs=[
        ({0:1,1:1,2:1},[3,55,57,60,62,63,64,65,66,67]),
        ({0:0,1:1,3:0,4:0},[3,18,55,68,69,70,71,72,73,74]),
        ({0:1,5:1,6:1},[3,75,77,80,82,83,84,85,86,87]),
        ({0:0,5:1,7:0,8:0},[3,18,75,88,89,90,91,92,93,94]),
        ({0:1,9:1},None),({0:1,10:1},None),({9:1,10:1},None),
        ({0:0,11:1,12:1},[3,18,96,97,98,99,100,101,102,103])]
    for cond,K in proofs:
        root,adj=quotient(F,cond)
        if K is None:assert adj is None
        else:
            assert adj is not None and len(K)==len(set(K))==10
            assert all(u in adj and v in adj[u] for u,v in combinations(K,2))
    def valid(m):
        return not any(all(m[i]==b for i,b in cond.items()) for cond,_ in proofs)
    modes=[m for m in product((0,1),repeat=13) if valid(m)]
    assert len(modes)==2340 and len({m[:11] for m in modes})==732
    def colour(H,m):
        root,adj=quotient(H,dict(enumerate(m)))
        assert adj is not None
        clique=max(nx.find_cliques(nx.Graph(adj)),key=len)
        assert len(clique)<=9
        un=set(adj); w={}; masks={u:0 for u in adj}; counts={u:[0]*9 for u in adj}
        rng=random.Random(0); ties={v:rng.random() for v in sorted(adj)}
        nodes=0
        def assign(u,c):
            un.remove(u);w[u]=c
            for v in adj[u]&un:counts[v][c]+=1;masks[v]|=1<<c
        def undo(u,c):
            for v in adj[u]&un:
                counts[v][c]-=1
                if not counts[v][c]:masks[v]^=1<<c
            del w[u];un.add(u)
        for i,u in enumerate(clique):assign(u,i)
        def rec(used):
            nonlocal nodes
            nodes+=1
            if nodes>200000:raise RuntimeError('Search budget exhausted; no exclusion follows')
            if not un:return True
            u=max(un,key=lambda v:(masks[v].bit_count(),len(adj[v]&un),len(adj[v]),ties[v]))
            vals=[c for c in range(min(9,used+1)) if not(masks[u]>>c&1)]
            vals.sort(key=lambda c:sum(not(masks[v]>>c&1) for v in adj[u]&un))
            for c in vals:
                assign(u,c)
                if rec(max(used,c+1)):return True
                undo(u,c)
            return False
        assert rec(len(clique))
        return [w[root(v)] for v in range(n)]
    result={}
    for name,H in [('native_601',G),('all_41_nonport_face_chords',F|S)]:
        words={}
        for m in modes:
            key=''.join(map(str,m))
            w=list(map(int,saved[name][key])) if saved is not None else colour(H,m)
            assert proper(w,H) and tuple(int(w[u]==w[v]) for u,v in ports)==m
            words[key]=w
        assert len(words)==2340
        if saved is not None:assert set(saved[name])==set(words)
        result[name]=words
        print(name, '2340/2340 independently checked witnesses',flush=True)
    print('106/601 rotations, exact port modes and fixed-drawing obstruction verified')
    return result

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate',type=Path,default=HERE/'mount_certificate.json')
    parser.add_argument('--saved-witnesses',type=Path)
    parser.add_argument('--write-witnesses',type=Path)
    args=parser.parse_args()
    result=check(json.loads(args.certificate.read_text()),json.loads(args.saved_witnesses.read_text()) if args.saved_witnesses else None)
    if args.write_witnesses:args.write_witnesses.write_text(json.dumps(result,indent=1)+'\n')
