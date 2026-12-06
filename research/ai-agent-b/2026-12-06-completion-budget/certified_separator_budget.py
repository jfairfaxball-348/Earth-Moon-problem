"""Necessary completion budgets from certified K6-join-C4 separator disks.

For each induced true-twin bank U=K6 with C4 external boundary S, both
completed pages must use a fill in its set X: a missing S diagonal,
or a bridge U--(V minus U,S). A page's fill set must hit every X.
Collapse universe edges by their obstruction incidence bitmask and
compute the exact cover number when the number of banks is modest.
"""
import argparse,collections,itertools as it,json,math
from pathlib import Path

def edge(u,v):return min(u,v),max(u,v)
def boundaries(n,E):
    V=set(range(n));N={v:set() for v in V}
    for u,v in E:
       assert 0<=u<v<n
       N[u].add(v);N[v].add(u)
    J=collections.defaultdict(set)
    for v,L in N.items():J[frozenset(L|{v})].add(v)
    rows=[]
    for A,U in sorted(J.items(),key=lambda x:sorted(x[1])):
       S=A-U;W=V-U-S
       if len(U)!=6 or len(S)!=4 or not W:continue
       assert all(v in N[u] for u,v in it.combinations(U,2)) and all(N[u]-U==S for u in U)
       ports={edge(u,v) for u,v in it.combinations(S,2) if v in N[u]}
       if len(ports)!=4 or any(sum(v in e for e in ports)!=2 for v in S):continue
       bridges={edge(u,w) for u in U for w in W};diags=set(it.combinations(sorted(S),2))-ports
       assert not (E&(bridges|diags))
       rows.append((tuple(sorted(U)),tuple(sorted(S)),frozenset(bridges|diags)))
    return rows

def min_cover(X,max_banks=19):
    k=len(X);G=collections.defaultdict(int)
    for i,V in enumerate(X):
       for e in V:G[e]|=1<<i
    M={}
    for e,b in sorted(G.items()):M.setdefault(b,e)
    z=(1<<k)-1
    if not z:return 0,(),True
    # Lower bound via maximum number of the constraints any single
    # edge can hit, which is available regardless of the exact DP cap.
    lower=math.ceil(k/max(t.bit_count() for t in M))
    if k>max_banks:return lower,(),False
    keys=[b for b in M if not any(a!=b and a&b==b for a in M)]
    buckets=[tuple(b for b in keys if (b>>i)&1) for i in range(k)]
    from functools import lru_cache
    @lru_cache(None)
    def cover(t):
       if not t:return ()
       i=min((j for j in range(k) if (t>>j)&1),key=lambda j:len(buckets[j]))
       return min(((b,*cover(t&~b)) for b in buckets[i]),key=lambda q:(len(q),q))
    q=cover(z);assert q and len(q)>=lower
    return len(q),tuple(M[b] for b in q),True

def needed(n,E):
    B=boundaries(n,E);t,cover,exact=min_cover([r[2] for r in B])
    d=6*n-12-len(E)
    return {'n':n,'edges':len(E),'total_deficit':d,'required_per_page':t,
            'cover_bound_exact':exact,'example_access_set':cover,
            'separators':[{'shore':U,'ports':S,'escape_arcs':len(V)} for U,S,V in B],
            'literal_exclusion':d<2*t}

def main():
 p=argparse.ArgumentParser();p.add_argument('graphs',nargs='+');p.add_argument('--out',required=True);a=p.parse_args()
 Z=[]
 for f in a.graphs:
    H=json.loads(Path(f).read_text())
    E=set(map(tuple,H['edges']));q=needed(H['n'],E);q['source']=f;Z.append(q)
 Path(a.out).write_text(json.dumps(Z,indent=2)+'\n')
 for q in Z:
    if q['literal_exclusion'] or q['separators']:print(q)
if __name__=='__main__':main()
