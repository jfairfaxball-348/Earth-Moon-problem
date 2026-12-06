"""Complete clean selective-shadow lifts over any critical factor with two disjoint K7s."""
import argparse,collections,itertools as it,json
from pathlib import Path
from factor_census import census as factors

def clique(Z):return set(it.combinations(sorted(Z),2))
def neighbours(n,E):
    N={u:set() for u in range(n)}
    for u,v in E:N[u].add(v);N[v].add(u)
    return N

def cliques(N,k):
    def rec(S,T):
        if len(S)==k:yield S;return
        for j,u in enumerate(T[:max(0,len(T)-k+len(S)+1)]):
            yield from rec(S+[u],[w for w in T[j+1:] if w in N[u]])
    return rec([],sorted(N))

def literal(G,groups):
    N=neighbours(16,G);active=set().union(*groups)
    Z=G|{(u,16) for u in range(16) if u not in active}
    for i,S in enumerate(groups,17):
        Z.add((16,i));Z.update((u,i) for u in set().union(*(N[w] for w in S)))
    n=17+len(groups)
    return n,Z

def covers():
 T=collections.Counter()
 for q in reversed(factors()['rows']):
    m=q['m'];s=q['sizes'];a=q['holes']
    H=set(map(tuple,q['edges']));U=H|{(u,15) for u in range(15)};B=clique(range(15))-H
    role={14:100,15:101};i=0
    for j,(z,(x,y)) in enumerate(zip(s,a)):
       for k in range(z):role[i+k]=4*j+(k>=x);role[7+i+k]=4*j+2+(k>=y)
       i+=z
    cuts={}
    for e in sorted(U):cuts.setdefault(tuple(sorted(role[u] for u in e)),e)
    for deleted in [*cuts.values(),None]:
       G=U-({deleted} if deleted else set())
       initial=74-len(G);N=neighbours(16,G)
       W=list(map(set,cliques(N,8)))
       pools=[]
       for k in range(1,6):
          for Z in it.combinations(range(16),k):
             if clique(Z)&G:continue
             assert k<=4
             A=set().union(*(N[v] for v in Z));d=len(A)-k-5
             assert d>=0
             if d<=initial:pools.append((frozenset(Z),d))
       def mark(v):return -(1+deleted.index(v)) if deleted and v in deleted else role[v]
       seen=set()
       def walk(i,selected,groups,b):
          key=tuple(sorted(tuple(sorted(map(mark,Z))) for Z in groups))
          if key not in seen:
             seen.add(key)
             T['unremoved_group_roles' if deleted is None else 'cleared_group_roles']+=1
             if any(len(K&selected)<2 for K in W):
                 T['unremoved_K8' if deleted is None else 'cleared_K8']+=1
             else:
                n,E=literal(G,groups);assert len(E)==6*n-12-b
                if next(cliques(neighbours(n,E),9),None):
                    T['initial_K9']+=1
                else:
                    # Any retained extra old edge increases literal edge count
                    # by at least one; larger shadow neighbourhoods cannot
                    # compensate it. Every unresolved core has at most one unit.
                    assert deleted and b<=1,(q['m'],deleted,b)
                    T['initial_needing_palette']+=1
                    yield n,E
                    if b:
                       for e in sorted(B):
                          if any(set(e)<=S for S in groups):continue
                          n,Q=literal(G|{e},groups)
                          if len(Q)>6*n-12:T['extra_density']+=1;continue
                          if next(cliques(neighbours(n,Q),9),None):T['extra_K9']+=1;continue
                          T['extra_needing_palette']+=1
                          yield n,Q
          for j in range(i,len(pools)):
             S,c=pools[j]
             if c<=b and not S&selected:yield from walk(j+1,selected|S,groups+[S],b-c)
       yield from walk(0,frozenset(),[],initial)
 return T

def deck():
 C=covers();rows=[]
 while True:
    try:rows.append(next(C))
    except StopIteration as z:return z.value,rows

def main():
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args()
 s,h=deck();print(s)
 f=Path(__file__).with_name('palettes.json')
 D=json.loads(f.read_text());A=D['bank'];J=D['index']
 assert len(J)==len(h)==2566 and len(A)==192 and set(J)==set(range(len(A)))
 for (n,E),i in zip(h,J):
    c=A[i];assert len(c)==n and all(type(t)==int and 0<=t<9 for t in c)
    assert all(c[u]!=c[v] for u,v in E)
 print(len(J),'literal proper nine-colourings checked using',len(A),'palettes')
 a.out.write_text(json.dumps(dict(counts=s,graphs=[dict(n=n,edges=sorted(E)) for n,E in h]),separators=(',',':'))+'\n')
if __name__=='__main__':main()
