from matrices import matrices,build
from surfaces import formula
from pysat.solvers import Solver
import time,json,gzip
def run(m):
    key=''.join(map(str,m)); start=time.time();cuts=[]
    while True:
        markers=[]
        n,c=formula(m,cuts,markers)
        with Solver(name='glucose4',bootstrap_with=c,with_proof=True) as s:
            s.conf_budget(250000)
            ok=s.solve_limited()
            print(key,round(time.time()-start,3),'cuts',len(cuts),'SAT',ok,s.accum_stats(),flush=True)
            if ok is None:return
            if not ok:
                lines=s.get_proof()
                with gzip.open(key+'.rup.gz','wt',compresslevel=4) as f:
                    for line in lines:
                        if not line.startswith('d'):f.write(line+'\n')
                    if not lines or lines[-1].strip()!='0':f.write('0\n')
                json.dump(cuts,open(key+'.cuts.json','w'))
                return
            M=set(s.get_model())
            before=len(cuts)
            for l,fs in enumerate(markers):
                for a in range(13):
                    adj={}
                    for t,v in fs.items():
                        if a in t and v in M:
                            x,y=sorted(set(t)-{a})
                            adj.setdefault(x,[]).append(y);adj.setdefault(y,[]).append(x)
                    rem=set(adj)
                    while rem:
                        cycle=[min(rem)]
                        while True:
                            x=cycle[-1]
                            rem.remove(x)
                            y=next((v for v in adj[x] if v in rem),None)
                            if y is None:break
                            cycle.append(y)
                        if len(cycle)==len(adj):break
                        cuts.append([l,a,cycle])
            if len(cuts)==before:
                import networkx as nx
                P=[[e for i,e in enumerate(sorted(build(m)),1)if ((i in M)==(l==0))]for l in [0,1]]
                if all(nx.check_planarity(nx.Graph(p))[0]for p in P):
                    json.dump(P,open(key+'.layers.json','w'))
                    return
                raise ValueError('need additional constraints')
if __name__=='__main__':
    for m in matrices():run(m)
