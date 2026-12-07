"""Reconstruct real shared-guard constructions and independently check saved geometry."""
import base64,gzip,itertools as it,json,collections,hashlib
from pathlib import Path
import networkx as nx
D=Path(__file__).parent
def e(a,b):return tuple(sorted((a,b)))
def word(c,E,k,n):
    assert len(c)==n and all(0<=x<k for x in c) and all(c[u]!=c[v] for u,v in E)
def planar(E):
    ok,r=nx.check_planarity(nx.Graph(sorted(E)));assert ok;r.check_structure()
    return r
def colour(G,k,fixed=None):
    if fixed is None:
        K=max(nx.find_cliques(G),key=len)
        if len(K)>k:return None
        fixed=dict(zip(K,range(len(K))))
    c=dict(fixed);N={u:set(G[u])for u in G}
    def dfs():
        if len(c)==len(G):return c.copy()
        a,u=min(((set(range(k))-{c[w]for w in N[v]if w in c},v)for v in G if v not in c),key=lambda q:(len(q[0]),-len(N[q[1]]),q[1]))
        for x in sorted(a):
            c[u]=x;r=dfs()
            if r is not None:return r
            del c[u]
        return None
    assert all(c[u]!=c[v]for u,v in G.edges()if u in c and v in c)
    return dfs()
def sha(E):return hashlib.sha256(json.dumps(sorted(E),separators=(',',':')).encode()).hexdigest()
def move(E,U,M):return {e(M.get(u,u),M.get(v,v))for u,v in E if {u,v}&U}
def donor(G,H,U,p,old,new):
    M=dict(zip(old,new));V=U|set(old)
    assert len(set(M.get(u,u)for u in V))==len(V)
    assert all(H.has_edge(M.get(u,u),M.get(v,v))for u,v in G.subgraph(V).edges())
    assert all(any(H.has_edge(M.get(u,u),v)for v in p)for u in V)
def compact():
    src=json.loads(gzip.decompress(base64.b64decode((D.parent/'mission-006-repaired-36-203/source-17-35.b64').read_text())))
    A=set(range(10,27));B=set(range(27,36));F=set(it.combinations(range(10),2))-{(2,3),(4,5)}
    graphs=[]
    for r in src['38_restrictions'][:2]:
        J=r['map'];E={e(J[u],J[v])for u,v in r['edges']};G=nx.Graph(sorted(E));assert len(E)==203
        assert colour(G.subgraph(A|{1,8}),8) is None and colour(G.subgraph(B|{0,1}),8) is None
        graphs.append(G)
    def gen(one):
        for row,G in enumerate(graphs):
            E=set(map(tuple,G.edges()))
            if one:
                for u,v in it.permutations([0,1,4,5,6,7,8,9],2):
                    if e(u,v) not in F:continue
                    L=move(E,A,{8:u,1:v});H=nx.Graph(sorted(F|L))
                    for x in A:
                        if not any(H.has_edge(x,p)for p in (4,5)):continue
                        for y in set(H[x])&set(range(10))-{4,5}:
                            if not any(e(y,p)in F for p in (4,5)):continue
                            for a,b in [(x,y),(y,x)]:
                                yield row,[u,v],[a,b],F|L|move(E,B,{0:a,1:b})
            else:
                for p,q in it.product((4,5),(2,3)):
                    for a,b in it.product((0,1),repeat=2):
                        for x,y in it.product(sorted(A),sorted(B)):
                            L=[None,None];R=[None,None];L[a]=p;L[1-a]=y;R[b]=q;R[1-b]=x
                            if not(G.has_edge(x,[8,1][a])and G.has_edge(x,q)and G.has_edge(y,[0,1][b])and G.has_edge(y,p)):continue
                            yield row,L,R,F|move(E,A,dict(zip([8,1],L)))|move(E,B,dict(zip([0,1],R)))
    allrep=[]
    for one,unique,reps in [(True,960,112),(False,576,240)]:
        seen=set();bucket=collections.defaultdict(list);out=[]
        for row,L,R,Z in gen(one):
            key=tuple(sorted(Z))
            if key in seen:continue
            seen.add(key);G=graphs[row];H=nx.Graph(key)
            assert len(Z)in (202,203)and len(H)==36 and min(len(set(H[u])&set(H[v]))for u,v in Z)>=2
            assert set(it.combinations(range(10),2))-Z=={(2,3),(4,5)}
            donor(G,H,A,(2,3),[8,1],L);donor(G,H,B,(4,5),[0,1],R)
            for x in H:H.nodes[x]['part']=0 if x<10 else 1 if x in A else 2
            h=nx.weisfeiler_lehman_graph_hash(H,node_attr='part')
            if any(nx.is_isomorphic(H,K,node_match=lambda i,j:i['part']==j['part'])for K in bucket[h]):continue
            c=colour(H,10,{i:i for i in range(10)});assert c is not None;word([c[i]for i in range(36)],Z,10,36)
            bucket[h].append(H);out.append(dict(row=row,L=L,R=R,edges=list(key),ten=[c[i]for i in range(36)]))
        assert len(seen)==unique and len(out)==reps
        print('compact',one,'unique',unique,'representatives',reps,'edge counts',collections.Counter(len(r['edges'])for r in out))
        allrep+=out
    with (D/'screen-input.txt').open('w')as f:
        print(len(allrep),file=f)
        for r in allrep:
            print(len(r['edges']),file=f)
            for u,v in r['edges']:print(u,v,file=f)
    (D/'compact-generated.json').write_text(json.dumps(allrep))
def roomy():
    z=json.loads((D.parent/'mission-007-repaired-70-405/source.json').read_text());q=z['target'];J=z['quotient_map']
    E=set(map(tuple,q['edges']));G=nx.Graph(sorted(E));P=[set(map(tuple,z[k]))for k in('edges_part1','edges_part2')]
    I=[(t['image'],[t['image'][i]for i in t['ports']],t['guards'])for t in q['tiles']]
    U=[set(X)-set(p)-set(g)for X,p,g in I];R=[];seen=set()
    for X,p,g in I:assert colour(G.subgraph(set(X)-set(p)),8)is None
    for t,(X,p,g)in enumerate(I):
        for j in range(4):
            if j==t:continue
            for old in g:
                other=next(v for v in g if v!=old)
                for x in sorted(U[j]):
                    if not G.has_edge(x,other)or not any(G.has_edge(x,w)for w in p):continue
                    oldE={f for f in E if old in f and set(f)&U[t]}
                    Z=(E-oldE)|{e(x,v if u==old else u)for u,v in oldE};key=tuple(sorted(Z))
                    if key in seen:continue
                    seen.add(key);H=nx.Graph(key);assert len(Z)==405 and len(H)==70
                    for i,(Y,pp,gg)in enumerate(I):
                        new=[x if i==t and a==old else a for a in gg]
                        donor(G,H,U[i],pp,gg,new)
                    c=colour(H,10,{i:q['colouring10'][i]for i in range(10)});assert c is not None
                    word([c[i]for i in range(70)],Z,10,70)
                    W=[set(),set()]
                    for k,pag in enumerate(P):
                        for a,b in pag:
                            u,v=J[a],J[b]
                            if old in(u,v)and {u,v}&U[t]:a,b=e(J.index(x),b if u==old else a)
                            W[k].add(e(a,b))
                    assert not W[0]&W[1]and len(W[0]|W[1])==405 and {e(J[a],J[b])for a,b in W[0]|W[1]}==Z
                    R.append(dict(move=[t,j,old,x],E=Z,W=W,ten=[c[i]for i in range(70)]))
    assert len(R)==53
    direct=sum(all(nx.check_planarity(nx.Graph(sorted(w)))[0]for w in r['W'])for r in R);assert direct==20
    print('roomy',len(R),'direct full lifts',direct)
    def decode(E,b,missing=None):
        E=sorted(E);s=bin(int.from_bytes(base64.b64decode(b),'big'))[2:].zfill(len(E));assert len(s)==len(E)
        W=[set(),set(),set()]
        for k,f in enumerate(E):W[2 if k==missing else int(s[k])].add(f)
        for w in W[:2]:planar(w)
        return W
    full={};folded=[]
    for l in (D/'records.txt').read_text().splitlines():
        a=l.split()
        if a[0]=='L':
            i,t,j,old,x=map(int,a[1:6]);r=R[i];assert r['move']==[t,j,old,x]
            W=decode(r['W'][0]|r['W'][1],a[6]);word(list(map(int,a[7])),W[0]|W[1],9,76);word(list(map(int,a[8])),r['E'],10,70)
            full[i]=W
            print('full',i,list(map(len,W)))
        else:
            k,i,v,u,mi=map(int,a[1:6]);r=R[i];assert J[v]==J[u] and i in full
            E={e(u if a==v else a,u if b==v else b)for a,b in full[i][0]|full[i][1]}
            W=decode(E,a[6],mi);assert sum(map(len,W))==405 and len(W[2])==1
            assert {e(J[a],J[b])for a,b in E}==r['E'] and len(set(it.chain.from_iterable(E)))==75
            assert all(not nx.check_planarity(nx.Graph(sorted(w|W[2])))[0]for w in W[:2])
            # A possible single ejection must remove an edge from a Kuratowski witness.
            for w in W[:2]:
                ok,K=nx.check_planarity(nx.Graph(sorted(w|W[2])),counterexample=True);assert not ok
                for f in set(map(lambda x:e(*x),K.edges()))&w:assert not nx.check_planarity(nx.Graph(sorted((w|W[2])-{f})))[0]
            folded.append(dict(target=i,fold=[v,u],pages=[sorted(w)for w in W[:2]],missing=sorted(W[2]),hash=sha(r['E'])))
            print('folded',i,list(map(len,W)),W[2],sha(r['E']))
    assert len(full)==21 and len(folded)==3
    count=0
    for i,W in full.items():
        for v in [36,37,55,56,74,75]:
            u=J.index(J[v]);assert all(not nx.check_planarity(nx.Graph(sorted({e(u if a==v else a,u if b==v else b)for a,b in w})))[0]for w in W[:2]);count+=1
    assert count==126
    (D/'roomy-generated.json').write_text(json.dumps([dict(move=r['move'],edges=sorted(r['E']),ten=r['ten'])for r in R]))
    (D/'folded-generated.json').write_text(json.dumps(folded))
if __name__=='__main__':compact();roomy()
