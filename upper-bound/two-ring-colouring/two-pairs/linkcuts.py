"""Optional. Find the short closed links needed by the 3002 proof."""
from cnf import formula
from pysat.solvers import Solver
import json
m=(3,0,0,2)
labels=[]
n,c=formula(m,labels=labels)
cuts=[]
with Solver(name='cadical195',bootstrap_with=c) as s:
    while s.solve():
        before=len(cuts)
        M=set(s.get_model())
        for layer,face in enumerate(labels):
            for a in range(15):
                adj={}
                for t,v in face.items():
                    if a in t and v in M:
                        x,y=sorted(set(t)-{a})
                        adj.setdefault(x,[]).append(y)
                        adj.setdefault(y,[]).append(x)
                rem=set(adj)
                while rem:
                    z=min(rem)
                    cycle=[z]
                    while True:
                        x=cycle[-1]
                        rem.remove(x)
                        y=next((v for v in adj[x] if v in rem),None)
                        if y is None:break
                        cycle.append(y)
                    if len(cycle)==len(adj):
                        break
                    cuts.append([layer,a,cycle])
                    fs=[face[tuple(sorted((a,b,d)))] for b,d in zip(cycle,cycle[1:]+cycle[:1])]
                    for t,v in face.items():
                        if a in t and not (set(t)-{a})<=set(cycle):
                            s.add_clause([-f for f in fs]+[-v])
        assert len(cuts)>before
print(len(cuts))
json.dump(cuts,open('cuts.json','w'))
