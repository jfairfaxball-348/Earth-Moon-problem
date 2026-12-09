#!/usr/bin/env python3
"""Target-specific adapter of Cegar.seed_small, C's optional-edge LNS and covered.py.
Only the fixed weighted 27/146 target; two independently checked GHA incumbents.
A solver UNSAT is scoped/unprooflogged, never a certified negative.
"""
import argparse
import ctypes as C
import itertools as it
import json
import random
import sys
import threading
import time
from pathlib import Path

import networkx as nx
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Glucose4

from run_actions import ROOT, check, load, record, require, write
sys.path.insert(0, str(ROOT / "tools"))
from biplanar_cegar import Cegar

STARTS = [
    "11001110101111101010110211100101011211100011111100000110000000001110200000001010000111111111001101011100112201100210011000101011120000010101100000",
    "11000110101111101010110111100100011111101011211100000110000200001110200000000110000111111111101101011100112201000110021000101011120000010101100000",
]
WORDS = ["254625310401374482563678713", "256275310301368482563478814"]
ARTIFACTS = [16286195001, 16284464036]
SOURCE_RUN = 48259360355


class Exact:
    def __init__(self, args, n, edges, owners, out):
        self.a, self.n, self.edges, self.start, self.out = args, n, edges, owners, out
        self.m = len(edges)
        self.idx = {e: i for i,e in enumerate(edges)}
        self.pool = IDPool()
        self.x = [[self.pool.id(("page",i,p)) for p in (0,1)] for i in range(self.m)]
        self.present = [self.pool.id(("present",i)) for i in range(self.m)]
        self.keys = set()
        self.static = 0
        self.lazy = 0
        self.calls = 0
        self.models = 0
        self.solver = Glucose4()
        self.rng = random.Random(9000+args.lane+100*args.phase+1000*["insert","repair","full"].index(args.mode))
        self.cutpath = out / "cuts.jsonl"
        self.oracle = C.CDLL(str(args.oracle.resolve()))
        self.oracle.init.argtypes = [C.c_int,C.c_int,C.POINTER(C.c_int)]
        self.oracle.init.restype = None
        self.oracle.witness.argtypes = [C.POINTER(C.c_int),C.c_int,C.POINTER(C.c_int)]
        self.oracle.witness.restype = C.c_int
        self.A = C.c_int*self.m
        self.buffer = self.A()
        self.oracle.init(n,self.m,(C.c_int*(2*self.m))(*[v for e in edges for v in e]))
        self.g = nx.Graph()
        self.g.add_nodes_from(range(n))
        self.g.add_edges_from(edges)
        for i,(a,b) in enumerate(self.x):
            p=self.present[i]
            self.add([-a,-b])
            self.add([-a,p]); self.add([-b,p]); self.add([-p,a,b])
        for p in (0,1):
            self.card([x[p] for x in self.x],3*n-6)
        # Reuse literal K5/K3,3 enumeration from the archived CEGAR tool.
        Cegar.seed_small(self,self.solver)
        self.static=len(self.keys)
        if self.cutpath.exists():
            for line in self.cutpath.read_text().splitlines():
                key=json.loads(line)
                self.cut(key,validate=True,persist=False)
        self.replayed=len(self.keys)-self.static
        self.covers=self.separation()
        phases=[]
        for i,p in enumerate(owners):
            phases.extend([self.x[i][j] if p==j else -self.x[i][j] for j in (0,1)])
        self.solver.set_phases(phases)

    def add(self, clause):
        self.solver.add_clause(clause)

    def card(self, lits, bound, at_least=False):
        enc = CardEnc.atleast if at_least else CardEnc.atmost
        for c in enc(lits=lits,bound=bound,vpool=self.pool,encoding=EncType.seqcounter).clauses:
            self.add(c)

    def cut(self, ids, validate=False, persist=False):
        key=tuple(sorted(set(ids)))
        require(len(key)>=9 and all(0<=i<self.m for i in key),"Bad obstruction indices")
        if key in self.keys:
            return False
        if validate:
            require(not nx.check_planarity(nx.Graph([self.edges[i] for i in key]))[0],
                    "Invalid nonplanarity cut")
        self.keys.add(key)
        for p in (0,1):
            self.add([-self.x[i][p] for i in key])
        if persist:
            with self.cutpath.open("a") as f:
                f.write(json.dumps(key)+"\n")
            self.lazy+=1
        return True

    def add_lemma(self, kedges, solver):
        # Called by the existing Cegar.seed_small enumerator, whose literal
        # K5 and K3,3 are nonplanar by Kuratowski's theorem.
        return self.cut([self.idx[tuple(sorted(e))] for e in kedges])

    def separation(self):
        # Existing C covered-K8 all-length separation lemma, guarded for
        # optional edges. Guard by a complete literal clique and one actual
        # covering spoke per clique vertex (both alternatives not required).
        def ei(u,v): return self.idx[tuple(sorted((u,v)))]
        def separate(a,b,Q,p,prefix,tag):
            Y={u:self.pool.id(("side",tag,p,u)) for u in range(self.n) if u not in Q}
            self.add(prefix+[Y[a]])
            self.add(prefix+[-Y[b]])
            for i,(u,v) in enumerate(self.edges):
                if u in Y and v in Y:
                    x=self.x[i][p]
                    self.add(prefix+[-x,-Y[u],Y[v]])
                    self.add(prefix+[-x,Y[u],-Y[v]])
        cliques=[set(c) for c in nx.enumerate_all_cliques(self.g) if len(c)==8]
        count=0
        for a,b in nx.non_edges(self.g):
            for Q in cliques:
                if a in Q or b in Q or not Q<=set(self.g[a])|set(self.g[b]):
                    continue
                need=[ei(u,v) for u,v in it.combinations(sorted(Q),2)]
                need += [ei(a,u) if self.g.has_edge(a,u) else ei(b,u) for u in sorted(Q)]
                guard=[-self.present[i] for i in need]
                switch=self.pool.id(("cover",count))
                separate(a,b,Q,0,guard+[-switch],count)
                separate(a,b,Q,1,guard+[switch],count)
                count+=1
        return count

    def solve(self, deadline, assumptions=()):
        remaining=deadline-time.monotonic()
        if remaining<=0: return None
        timer=threading.Timer(remaining,self.solver.interrupt)
        timer.daemon=True
        timer.start()
        try:
            self.calls+=1
            return self.solver.solve_limited(assumptions=list(assumptions),expect_interrupt=True)
        finally:
            timer.cancel()
            timer.join()
            self.solver.clear_interrupt()

    def smoke(self):
        # Positive control on the actual incumbent, before objective/radius.
        # This exercises all seeded cuts and conditional separation constraints.
        fixed=[x if self.start[i]==p else -x for i,row in enumerate(self.x)
               for p,x in enumerate(row)]
        require(self.solve(time.monotonic()+90,fixed) is True,
                "Actual known partial rejected by SAT relaxation")
        require(self.solve(time.monotonic()+90,fixed+[-fixed[0]]) is False,
                "SAT contradiction control failed")
        for p in (0,1):
            require(self.oracle.witness(self.A(*self.start),p,self.buffer)==0,
                    "Native oracle rejected checked incumbent")
        # Native oracle negative control: put a literal K5 on page 0.
        K=next(c for c in nx.enumerate_all_cliques(self.g) if len(c)==5)
        q=[2]*self.m
        for e in it.combinations(sorted(K),2): q[self.idx[e]]=0
        k=self.oracle.witness(self.A(*q),0,self.buffer)
        require(k>0 and not nx.check_planarity(nx.Graph([self.edges[i] for i in self.buffer[:k]]))[0],
                "Native nonplanarity control failed")
        print("SMOKE_PASS",self.a.mode,self.a.lane,"static",self.static,"covered",self.covers,flush=True)

    def run(self, best, weights, word):
        placed=self.m-best.count(2)
        # All originally placed edges may be reassigned. Radius counts those
        # whose original page is lost, whether transferred or (repair only) deleted.
        changes=[-self.x[i][p] for i,p in enumerate(self.start) if p!=2]
        self.card(changes,self.a.radius)
        if self.a.mode=="insert":
            for i,p in enumerate(self.start):
                if p!=2: self.add([self.present[i]])
        if self.a.mode=="full":
            for p in self.present: self.add([p])
        else:
            self.card(self.present,placed+1,at_least=True)
        deadline=time.monotonic()+self.a.seconds
        status="UNKNOWN"
        last=0
        def receipt():
            write(self.out/"exact-receipt.json",dict(target=146,lane=self.a.lane,mode=self.a.mode,
                radius=self.a.radius,phase=self.a.phase,models=self.models,solver_calls=self.calls,
                static_cuts=self.static,replayed_lazy_cuts=self.replayed,new_lazy_cuts=self.lazy,
                covered_K8=self.covers,best_placed=self.m-best.count(2),status=status,
                source_run=SOURCE_RUN,source_artifact=ARTIFACTS[self.a.lane]))
        receipt()
        while time.monotonic()<deadline:
            res=self.solve(deadline)
            if res is None:
                status="UNKNOWN_TIME_LIMIT"
                break
            if res is False:
                status="SCOPED_SOLVER_UNSAT_UNCHECKED"
                break
            self.models+=1
            model=set(v for v in self.solver.get_model() if v>0)
            q=[0 if a in model else 1 if b in model else 2 for a,b in self.x]
            bad=False
            for p in (0,1):
                # Multiple witnesses from the actual nonplanar assignment.
                # A dropped edge is used only to get another valid cut.
                trial=q[:]
                for _ in range(5):
                    k=self.oracle.witness(self.A(*trial),p,self.buffer)
                    if not k: break
                    bad=True
                    ids=list(self.buffer[:k])
                    require(all(trial[i]==p for i in ids),"Oracle returned wrong-page edge")
                    added=self.cut(ids,validate=True,persist=True)
                    if _==0: require(added,"SAT model violates existing cut")
                    trial[self.rng.choice(ids)]=2
            if not bad:
                require(q.count(2)<best.count(2),"Solver failed improvement objective")
                # Cold NetworkX planarity/rotation check and original weighted colour proof.
                record(self.out,146,self.n,self.edges,weights,word,q,None)
                best=q
                print("IMPROVED_EXACT",self.m-q.count(2),"of",self.m,flush=True)
                if 2 not in q:
                    status="CERTIFIED_EXACT_TEN"
                    break
                self.card(self.present,self.m-q.count(2)+1,at_least=True)
            now=time.monotonic()
            if now-last>=60:
                print("PROGRESS",self.models,"models",self.lazy,"cuts","best",self.m-best.count(2),flush=True)
                receipt();last=now
        receipt()
        print((self.out/"exact-receipt.json").read_text(),flush=True)


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--lane",type=int,choices=[0,1],required=True)
    ap.add_argument("--mode",choices=["insert","repair","full"],required=True)
    ap.add_argument("--radius",type=int,required=True)
    ap.add_argument("--phase",type=int,required=True)
    ap.add_argument("--seconds",type=int,required=True)
    ap.add_argument("--oracle",type=Path,required=True)
    ap.add_argument("--out",type=Path,required=True)
    ap.add_argument("--smoke",action="store_true")
    a=ap.parse_args()
    require(0<=a.radius<=139 and 1<=a.seconds<=5400,"Budget invalid")
    a.out.mkdir(parents=True,exist_ok=True)
    n,edges,weights,word=load(146)
    start=list(map(int,STARTS[a.lane]))
    require(start.count(2)==7,"Wrong original incumbent")
    check(n,edges,start)
    w=list(map(int,WORDS[a.lane]))
    require(len(w)==n and max(w)<9 and all(p==2 or w[u]!=w[v] for (u,v),p in zip(edges,start)),
            "Initial partial colour word invalid")
    best=start
    incumbent=a.out/"incumbent.json"
    if incumbent.exists():
        d=json.loads(incumbent.read_text())
        require([tuple(e) for e in d["target_edges"]]==edges,"Checkpoint target mismatch")
        best=d["owners"]
        require(best.count(2)<=7,"Checkpoint regressed")
    record(a.out,146,n,edges,weights,word,best,None)
    if 2 not in best:
        print("Already complete; certificate replay passed",flush=True)
        return
    s=Exact(a,n,edges,start,a.out)
    try:
        s.smoke()
        if not a.smoke: s.run(best,weights,word)
    finally:
        s.solver.delete()


if __name__=="__main__":
    main()
