"""Exact 9-colour endpoint projections and alignment counts for the native joins."""
from collections import Counter, defaultdict
from itertools import permutations, combinations
import json
from pathlib import Path
import sys
from pysat.solvers import Cadical153

PORTS=((0,1,2,0),(0,1,2,2),(0,1,2,3))
def projections(vertices,edges,ports,pattern,query):
    def v(u,c):return 9*u+c+1
    k=max(pattern)+1
    with Cadical153() as s:
        for u in vertices:
            s.add_clause([v(u,c) for c in range(9)])
            for a,b in combinations(range(9),2):s.add_clause([-v(u,a),-v(u,b)])
        for u,w in edges:
            for c in range(9):s.add_clause([-v(u,c),-v(w,c)])
        for u,c in zip(ports,pattern):s.add_clause([v(u,c)])
        # Restricted growth on the queried positions only. Renaming free hues
        # globally leaves all pinned positions fixed.
        for i,u in enumerate(query):
            for c in range(k+1,9):
                s.add_clause([-v(u,c)]+[v(w,c-1) for w in query[:i]])
        out=[]
        while s.solve():
            model=set(s.get_model())
            a=tuple(next(c for c in range(9) if v(u,c) in model) for u in query)
            out.append(a)
            s.add_clause([-v(u,c) for u,c in zip(query,a)])
    assert len(out)==len(set(out))
    return sorted(out)
def join_counts(L,R,edges,k):
    f=9-k; ps=list(permutations(range(f))); everything=(1<<len(ps))-1
    fail=[[sum(1<<i for i,p in enumerate(ps) if a==p[b]) for b in range(f)] for a in range(f)]
    H=Counter()
    for a in L:
        for b in R:
            ban=0; rows=[0]*f; cols=[0]*f
            for i,j in edges:
                x,y=a[i],b[j]
                if x<k or y<k:
                    if x==y:
                        H['fixed']+=1;break
                else:
                    x-=k;y-=k
                    ban|=fail[x][y]
                    rows[x]|=1<<y;cols[y]|=1<<x
            else:
                keep=(everything^ban).bit_count()
                if keep:H['fits']+=1;H['aligned']+=keep
                elif (1<<f)-1 in rows or (1<<f)-1 in cols:H['zero']+=1
                else:H['multi']+=1
    return {t:H[t] for t in ('fixed','zero','multi','fits','aligned')}
def evaluate(base,chart,extra_right=()):
    P=base['ports']; shared=set(P); A=set(range(29)); B=set(base['second_map'])
    assert A&B==shared
    E={tuple(sorted(e)) for e in chart['edges']}; X=sorted(map(tuple,chart['added']))
    L=sorted({u for u,v in X});R=sorted({v for u,v in X}|set(extra_right))
    assert set(L)<=A-shared and set(R)<=B-shared
    F={e for e in E if set(e)<=A}; H={e for e in E if set(e)<=B}
    assert E==F|H|set(X)
    ix=[(L.index(u),R.index(v)) for u,v in X]
    o={}
    for p in PORTS:
        a=projections(A,sorted(F),P,p,L); b=projections(B,sorted(H),P,p,R)
        counts=join_counts(a,b,ix,max(p)+1)
        assert sum(counts[t] for t in ('fixed','zero','multi','fits'))==len(a)*len(b)
        row=dict(left=len(a),right=len(b),left_query=L,right_query=R,**counts)
        print(''.join(map(str,p)),row,flush=True)
        o[''.join(map(str,p))]=row
    return o
def main():
    P=Path(__file__).resolve().parent
    base=json.loads((P/'four-port-glue-54.json').read_text())
    names=sys.argv[1:] or ['cross-wing-299','cross-wing-302','row-open','row-frontier','row-filled']
    out={}
    for name in names:
        print(name,flush=True)
        out[name]=evaluate(base,json.loads((P/(name+'.json')).read_text()),(48,) if name.startswith('row-') else ())
    expected=json.loads((P/"endpoint-menu.json").read_text())
    assert all(out[k]==expected[k] for k in out)
    print(json.dumps(out,sort_keys=True))
if __name__=='__main__':main()
