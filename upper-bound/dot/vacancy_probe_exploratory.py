"""Targeted necessary-colouring probe on a fixed graph, not order enumeration.
Each added lazy clause has an explicit vacancy/Kempe witness.
"""
import argparse, json, random, time, math, sys, itertools
import networkx as nx
from pysat.solvers import Solver

def load(path):
    A,B=[nx.from_sparse6_bytes(s.strip().encode()) for s in open(path) if s.strip()]
    G=nx.compose(A,B)
    return G
class Board:
    def __init__(self,G,x,k=11,solver='cadical195',allfrozen=False,firstlayer=True):
        self.G=G;self.x=x;self.k=k;self.N={v:sorted(G[v]) for v in G}
        self.F={v:[w for w in G[v] if w!=x] for v in G if v!=x}
        self.vertices=sorted(self.F);self.root=sorted(G[x]);assert len(self.root)==k
        self.cv={(v,c):i*k+c+1 for i,v in enumerate(self.vertices) for c in range(k)}
        self.fv={v:len(self.cv)+i+1 for i,v in enumerate(self.vertices)}
        self.sat=Solver(name=solver)
        self.clauses_count=0;self.cuts=[];self.hashes=set();self.zv={};self.nextid=len(self.cv)+len(self.fv)+1
        self.cnf()
        for v in self.root:self.add([self.fv[v]])
        if allfrozen:
            for v in self.vertices:self.add([self.fv[v]])
        if firstlayer:
            for v in self.root:
                for u in self.F[v]:
                    if u in self.root:continue
                    for c in range(k):
                        if c==self.root.index(v):continue
                        neg=[-self.cv[u,c]]+[self.cv[w,c] for w in self.F[v] if w!=u]
                        self.add([self.fv[u]]+neg)
                        # Reciprocal uniqueness: if u outside N(x), two shifts
                        # x<-v<-u must leave another p-neighbour of u.
                        self.add(neg+[self.cv[w,self.root.index(v)] for w in self.F[u] if w!=v])
    def add(self,cl):
        self.sat.add_clause(cl);self.clauses_count+=1
    def cnf(self):
        for v in self.vertices:
            l=[self.cv[v,c] for c in range(self.k)];self.add(l)
            for a,b in itertools.combinations(l,2):self.add([-a,-b])
            for c in range(self.k):self.add([-self.fv[v],self.cv[v,c]]+[self.cv[w,c] for w in self.F[v]])
        for a,b in self.G.edges:
            if self.x in (a,b):continue
            for c in range(self.k):self.add([-self.cv[a,c],-self.cv[b,c]])
        for c,v in enumerate(self.root):self.add([self.cv[v,c]])
    def coloring(self,model):
        pos=set(v for v in model if v>0)
        f={v:next(c for c in range(self.k) if self.cv[v,c] in pos) for v in self.vertices};f[self.x]=-1
        return f
    def cut(self,cl,why):
        key=tuple(sorted(set(cl)))
        if any(-q in key for q in key):raise ValueError('tautological cut')
        if key in self.hashes:return False
        self.hashes.add(key);self.add(list(key))
        self.cuts.append((list(key),why))
        return True
    def shift_state(self,f,path):
        """Return current source mapping & precondition negation for actual legal path.
        src[v] is original vertex supplying current colour (-1=vacancy).
        """
        src={v:v for v in self.vertices};src[self.x]=-1
        pre=set()
        for u,v in zip(path,path[1:]):
            assert src[u]==-1 and src[v]!=-1 and v in self.N[u]
            c=f[src[v]];pre.add(-self.cv[src[v],c])
            for w in self.N[u]:
                if w==v:continue
                assert src[w]!=-1 and f[src[w]]!=c
                pre.add(self.cv[src[w],c])
            src[u],src[v]=src[v],-1
        return src,pre
    def cut_missing(self,f,path,c):
        src,pre=self.shift_state(f,path);v=path[-1]
        assert all(f[src[w]]!=c for w in self.N[v])
        cl=list(pre)+[self.cv[src[w],c] for w in self.N[v]]
        return self.cut(cl,{'kind':'vacant','path':path,'color':c})
    def kempe_components(self,now,v,i,j):
        # union of components meeting neighbours of i; fail only if no j-neighbour inside
        starts=[w for w in self.N[v] if now[w]==i]
        seen=set(starts); q=list(starts)
        for u in q:
            for w in self.N[u]:
                if now[w] in (i,j) and w not in seen:
                    seen.add(w);q.append(w)
        if any(now[w]==j and w in seen for w in self.N[v]):return None
        return seen
    def pairvar(self,u,v,i,j):
        # True iff original sources u,v have opposite chosen colours.
        assert u!=v and u!=self.x and v!=self.x
        if u>v:u,v=v,u
        if i>j:i,j=j,i
        key=(u,v,i,j)
        if key in self.zv:return self.zv[key]
        z=self.nextid;self.nextid+=1;self.zv[key]=z
        ui,uj,vi,vj=self.cv[u,i],self.cv[u,j],self.cv[v,i],self.cv[v,j]
        self.add([-z,ui,uj]);self.add([-z,vi,vj]);self.add([-z,-ui,-vi]);self.add([-z,-uj,-vj])
        self.add([z,-ui,-vj]);self.add([z,-uj,-vi])
        return z
    def cut_kempe(self,f,path,i,j,C):
        src,pre=self.shift_state(f,path);v=path[-1]
        now={u:f[src[u]] if src[u]!=-1 else -1 for u in src}
        # C need not stay bichromatic in a future model; if no i-j edge
        # crosses C, swap all i/j vertices currently in C.  Ensure it contains
        # all i-neighbours and no j-neighbour of the current vacancy.
        for w in self.N[v]:
            if w in C:
                assert now[w]!=j;pre.add(self.cv[src[w],j])
            else:
                assert now[w]!=i;pre.add(self.cv[src[w],i])
        for u in C:
            for w in self.N[u]:
                if w!=v and w not in C:
                    assert {now[u],now[w]}!={i,j}
                    pre.add(self.pairvar(src[u],src[w],i,j))
        return self.cut(pre,{'kind':'kempe-cut','path':path,'colors':[i,j],'component':sorted(C)})
    def find_moves(self,f,budget=5000,limitcuts=100,seed=0,depthcap=None):
        """Search actual dynamic vacancy moves, not static uniqueness arcs.
        Simple paths of unbounded length (except optional explicit cap).
        Prioritize shallow paths, then random long paths with deterministic seeds.
        Every cut sound irrespective of search completeness.
        """
        start=len(self.cuts);rng=random.Random(seed);nodes=0;deep=0
        # breadth-first limited prefix, then random walks with no artificial radius limit.
        from collections import deque
        q=deque([([self.x],f)])
        seen=set()
        while q and nodes<budget//2 and len(self.cuts)-start<limitcuts:
            path,now=q.popleft();v=path[-1];nodes+=1;deep=max(deep,len(path)-1)
            cols={now[w] for w in self.N[v]}
            absent=next((c for c in range(self.k) if c not in cols),None)
            if absent is not None:
                self.cut_missing(f,path,absent);continue
            # At root and every reached vacancy test all pairs. Since extending J
            # by a swap is a proper full colouring, each witness is valid.
            bad=False
            for i in range(self.k):
                for j in range(i+1,self.k):
                    C=self.kempe_components(now,v,i,j)
                    if C is not None:
                        self.cut_kempe(f,path,i,j,C);bad=True
                        if len(self.cuts)-start>=limitcuts:break
                if len(self.cuts)-start>=limitcuts:break
            if bad:
                if len(path)==1 and len(self.cuts)>start:return len(self.cuts)-start,nodes,deep
                continue
            if depthcap is not None and len(path)-1>=depthcap:continue
            occ={}
            for w in self.N[v]:occ.setdefault(now[w],[]).append(w)
            for c,ns in occ.items():
                if len(ns)!=1 or ns[0] in path:continue
                w=ns[0];new=dict(now);new[v]=c;new[w]=-1
                sig=tuple(new[u] for u in sorted(new))
                if sig in seen:continue
                seen.add(sig);q.append((path+[w],new))
        # Random simple paths can go arbitrary distance, and are used only to
        # discover legal witnesses, never to assert exhaustive reachability.
        while nodes<budget and len(self.cuts)==start:
            now=dict(f);path=[self.x]
            while nodes<budget and len(self.cuts)-start<limitcuts:
                v=path[-1];nodes+=1;deep=max(deep,len(path)-1)
                cols={now[w] for w in self.N[v]}
                absent=next((c for c in range(self.k) if c not in cols),None)
                if absent is not None:self.cut_missing(f,path,absent);break
                pairs=list(itertools.combinations(range(self.k),2));rng.shuffle(pairs)
                bad=False
                for i,j in pairs:
                    C=self.kempe_components(now,v,i,j)
                    if C is not None:
                        self.cut_kempe(f,path,i,j,C);bad=True;break
                if bad:break
                if depthcap is not None and len(path)-1>=depthcap:break
                occ={}
                for w in self.N[v]:occ.setdefault(now[w],[]).append(w)
                options=[ns[0] for ns in occ.values() if len(ns)==1 and ns[0] not in path]
                if not options:break
                w=rng.choice(options);now[v],now[w]=now[w],-1;path.append(w)
        return len(self.cuts)-start,nodes,deep
def main():
    ap=argparse.ArgumentParser();ap.add_argument('graph');ap.add_argument('--root',type=int,default=0);ap.add_argument('--solver',default='cadical195')
    ap.add_argument('--allfrozen',action='store_true');ap.add_argument('--maxiter',type=int,default=1000);ap.add_argument('--budget',type=int,default=2000);ap.add_argument('--limitcuts',type=int,default=50);ap.add_argument('--depthcap',type=int);ap.add_argument('--prefix',required=True);ap.add_argument('--resume',action='store_true')
    a=ap.parse_args();G=load(a.graph);b=Board(G,a.root,solver=a.solver,allfrozen=a.allfrozen)
    if a.resume:
        with open(a.prefix+'.cuts.jsonl') as h:
            for l in h:
                d=json.loads(l);raise ValueError('resume using witness replay, not raw auxiliaries')
    t=time.time();print('START',len(G),len(G.edges),a.root,b.clauses_count,'allfrozen',a.allfrozen,flush=True)
    mode='a' if a.resume else 'w'
    with open(a.prefix+'.cuts.jsonl',mode,buffering=1) as out:
        for it in range(a.maxiter):
            t0=time.time();answer=b.sat.solve()
            if not answer:print('UNSAT',it,len(b.cuts),time.time()-t,flush=True);return
            f=b.coloring(b.sat.get_model())
            if a.allfrozen:
                print('ALLFROZEN SAT',time.time()-t,flush=True)
                json.dump(f,open(a.prefix+'.model.json','w'));return
            before=len(b.cuts)
            new,nodes,deep=b.find_moves(f,a.budget,a.limitcuts,it,a.depthcap)
            for cl,why in b.cuts[before:]:out.write(json.dumps({'clause':cl,'why':why},separators=(',',':'))+'\n')
            print(it,new,len(b.cuts),'visited',nodes,'deep',deep,'time',round(time.time()-t0,3),'total',round(time.time()-t,2),flush=True)
            if not new:
                json.dump(f,open(a.prefix+'.model.json','w'));print('NO NEW WITNESS (NOT LOCK PROOF)',flush=True);return
    print('LIMIT',len(b.cuts),time.time()-t,flush=True)
if __name__=='__main__':main()
