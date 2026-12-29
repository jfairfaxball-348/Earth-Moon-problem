"""Fixed-graph probe of all-size threshold closure from bounded neighbor groups.
This is NOT a graph-order enumeration.
"""
import argparse, json, time, collections, networkx as nx
def load(path):
    return [nx.from_sparse6_bytes(s.strip().encode()) for s in open(path) if s.strip()]
def matchings(ns, G):
    # each root-neighbour either unpaired or paired with a nonadjacent later neighbour
    def rec(left,p):
        if not left:
            if p:yield tuple(p)
            return
        v=left[0];rest=left[1:]
        yield from rec(rest,p)
        for i,w in enumerate(rest):
            if not G.has_edge(v,w):
                yield from rec(rest[:i]+rest[i+1:],p+[(v,w)])
    yield from rec(ns,[])
def partitions(ns,G):
    # enumerate partitions with independent groups; singletons left unmerged
    def rec(k,groups):
        if k==len(ns):
            p=[tuple(g) for g in groups if len(g)>1]
            if p:yield tuple(p)
            return
        v=ns[k]
        for g in groups:
            if all(not G.has_edge(v,w) for w in g):
                g.append(v);yield from rec(k+1,groups);g.pop()
        groups.append([v]);yield from rec(k+1,groups);groups.pop()
    yield from rec(0,[])
def closure(N,deg,groups,cache):
    ex=set(v for g in groups for v in g);r=collections.Counter()
    for g in groups:
        if g not in cache:
            ct=collections.Counter(z for v in g for z in N[v])
            cache[g]={z:m-1 for z,m in ct.items() if m>=2}
        r.update(cache[g])
    # min deg11, so no seed absent a reduction.
    S=set(v for v,m in r.items() if v not in ex and m>=deg[v]-10)
    q=list(S);cnt=collections.Counter()
    for v in q:
        for u in N[v]:
            if u in ex or u in S:continue
            cnt[u]+=1
            if cnt[u]>=deg[u]-10-r[u]:
                S.add(u);q.append(u)
    return S,q
def quotient(layer,S,groups,n):
    mp={v:g[0] for g in groups for v in g}
    edges=set()
    for a,b in layer:
        if a in S or b in S:continue
        a=mp.get(a,a);b=mp.get(b,b)
        if a!=b:edges.add((min(a,b),max(a,b)))
    return edges
def quotient_count(N,edgecount,S,groups):
    removed=sum(len(N[v])-len(N[v]&S)/2 for v in S)
    mp={v:g[0] for g in groups for v in g};T=set(mp);seen=set();original=0
    for v in T:
        for u in N[v]:
            if u in S or (u in T and u<v):continue
            original+=1;a=mp[v];b=mp.get(u,u);seen.add((min(a,b),max(a,b)))
    return int(edgecount-removed-original+len(seen))
def run(A,B,x,mode):
    G=nx.compose(A,B);N={v:set(G[v]) for v in G};deg=dict(G.degree());n=len(G)
    E=[list(A.edges),list(B.edges)];LN=[{v:set(J[v]) for v in J} for J in (A,B)];m=len(G.edges)
    ns=sorted(N[x]);cache={};sizes=collections.Counter();total=0;dense=0;layerdense=0;plan=0;t=time.time();best=None;wins=[]
    for groups in (matchings(ns,G) if mode=='pairs' else partitions(ns,G)):
        S,q=closure(N,deg,groups,cache);assert x in S
        total+=1;sizes[len(S)]+=1
        if best is None or len(S)>len(best['S']):best={'S':sorted(S),'groups':groups}
        nn=n-len(S)-sum(len(g)-1 for g in groups)
        if nn<3:
            wins.append({'groups':groups,'S':sorted(S),'order':q,'n':nn});break
        # A fast exact count using removed edges and overlap, then quotient
        # edges only when count might be feasible. All labels from original union.
        # Compute union edge reduction: e(S)+cut(S), then pair duplicate merges
        # (for arbitrary groups and cross-group duplicates accounted exactly).
        # For small S most groups fail even optimistic layer density, use local count:
        if quotient_count(N,m,S,groups)>6*nn-12:dense+=1;continue
        if any(quotient_count(J,len(e),S,groups)>3*nn-6 for J,e in zip(LN,E)):layerdense+=1;continue
        qe=[quotient(e,S,groups,n) for e in E];plan+=1
        if all(nx.check_planarity(nx.Graph(list(e)))[0] for e in qe):
            wins.append({'groups':groups,'S':sorted(S),'order':q,'n':nn})
            if len(wins)>=1:break
    return {'x':x,'mode':mode,'total':total,'sizes':dict(sizes),'union_density_fail':dense,'layer_density_fail':layerdense,'planarity_tests':plan,'wins':wins,'best':best,'secs':time.time()-t}
def main():
    ap=argparse.ArgumentParser();ap.add_argument('graph');ap.add_argument('--root',type=int);ap.add_argument('--mode',choices=['pairs','partitions'],default='pairs');a=ap.parse_args()
    A,B=load(a.graph);G=nx.compose(A,B)
    roots=[a.root] if a.root is not None else [v for v in G if G.degree(v)==11]
    for v in roots:print(json.dumps(run(A,B,v,a.mode),separators=(',',':')),flush=True)
if __name__=='__main__':main()
