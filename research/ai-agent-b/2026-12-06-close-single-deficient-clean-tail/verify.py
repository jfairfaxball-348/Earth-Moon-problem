"""Exact one-unit-deficient list factors when e(H)=60 and J has 18 edges."""
import argparse,collections,itertools as it,json
from pathlib import Path
from tail_support import clique,colour_general

def forest_shapes():
    bridge=lambda a,b:{a,b}
    B6=set(range(7,13));B5=set(range(7,12));A4=set(range(7,11))
    yield [B6,{7,13}]
    yield [B6,{13}]
    yield [B5,{7,12},{7,13}]
    yield [B5,{7,12},{8,13}]
    yield [B5,{7,12},{12,13}]
    yield [B5,{7,12,13}]
    yield [B5,{7,12},{13}]
    yield [B5,{12,13}]
    yield [A4,{7,11,12,13}]

def component_masks(Bs):
    D=[]
    for i,B in enumerate(Bs):
       S={i};W={*B};more=True
       while more:
          U={j for j,H in enumerate(Bs) if W&H}
          more=U!=S
          S=U;W=set().union(*(Bs[j] for j in S))
       if all(A!=S for A,_ in D):D.append((S,W))
    return D

def candidates(e=18,m=60):
    T=collections.Counter();records=[];seen=set()
    delta=m+e-77
    assert delta>=1
    for ix,Bs in enumerate([*forest_shapes(),[set(range(7,14))]]):
       S=set().union(*(clique(B) for B in Bs));d=e-len(S)
       if not delta<d<=7:continue
       assert set().union(*Bs)==set(range(7,14)) and all(len(A&B)<=1 for A,B in it.combinations(Bs,2))
       C=component_masks(Bs)
       if len(C)>d-delta:continue
       mark={j:i for i,(M,_) in enumerate(C) for j in M}
       for N0 in it.combinations(range(7,14),d):
          N=set(N0)
          if any(not N&W for _,W in C):continue
          A=[tuple(frozenset(Z) for Z in it.combinations(range(7),len(B)-1)
                   if not (N&B and mark[i] in Z)) for i,B in enumerate(Bs)]
          for P in it.product(*A):
             if any(P[i]&P[j] for i,j in it.combinations(range(len(Bs)),2) if Bs[i]&Bs[j]):continue
             L={v:set().union(*(P[j] for j,B in enumerate(Bs) if v in B)) for v in range(7,14)}
             for i,(_,V) in enumerate(C):
                 for v in V&N:L[v].add(i)
             L[14]=set(range(d-delta))
             E=clique(range(7))|S|{(v,14) for v in N}|{(u,v) for v in L for u in range(7) if u not in L[v]}
             assert len(E)==m
             key=tuple(sorted(E))
             T['assignments']+=1
             if key in seen:T['literal_alias']+=1;continue
             seen.add(key)
             # Fix old named K7 colours. A bounded backtrack on this
             # eight-vertex instance is independent of the Gallai generators.
             J=S|{(v,14) for v in N}
             def listcolour(D):
                if not D:return True
                u=min(D,key=lambda v:len(D[v]))
                for p in sorted(D[u]):
                   if listcolour({v:(Z-{p} if tuple(sorted((u,v))) in J else Z) for v,Z in D.items() if v!=u}):return True
                return False
             if listcolour(L):T['colourable']+=1;continue
             if not all(listcolour({u:Z for u,Z in L.items() if u!=v}) for v in L):T['misses_tail_criticality']+=1;continue
             if not all(colour_general(E,v,7) for v in range(7)):T['misses_clique_criticality']+=1;continue
             T['literal_critical']+=1
             records.append(dict(source=ix,n=15,edges=key))
    return dict(stats=T,rows=records)

def verify():
 # All Gallai forest block signatures on seven vertices with at
 # least eleven edges. A K7 is the only case above sixteen.
 B={(v-1,v*(v-1)//2) for v in range(2,8)}|{(4,5),(6,7)}
 S=set()
 def signatures(Q,d,e,R):
    if e>=11:S.add(tuple(R))
    for j,(v,w) in enumerate(Q):
       if d+v<=6:signatures(Q[j:],d+v,e+w,R+[(v,w)])
 signatures(sorted(B),0,0,[])
 assert S=={tuple(sorted((len(q)-1,len(clique(q))) for q in W if len(q)>1))
            for W in [*forest_shapes(),[set(range(7,14))]]}
 f=Path(__file__).with_name('evidence.json.gz')
 import gzip
 with gzip.open(f,'rt') as w:D=json.load(w)
 T=collections.Counter()
 for e in range(18,29):
  for m in range(55,61):
    if not 1<=m+e-77<=6:continue
    q=candidates(e,m);T['input_list_assignments']+=q['stats']['assignments']
    if not q['rows']:continue
    z=D.pop(f'{e}/{m}')
    rows=z['shapes'];A=z['aliases']
    assert len(q['rows'])==len(A)
    assert set(a for a,_ in A)==set(range(len(rows)))
    for r,(a,p) in zip(q['rows'],A):
        assert sorted(p)==list(range(15))
        assert sorted(tuple(sorted((p[u],p[v]))) for u,v in r['edges'])==list(map(tuple,rows[a]['edges']))
    T['critical_assignments']+=len(A);T['representatives']+=len(rows)
    T['nonempty_profiles']+=1
    if m<60:
       for r in rows:
          U=set(map(tuple,r['edges']))
          C=[set(W) for W in it.combinations(range(15),7) if clique(W)<=U]
          assert any(not W&V for W,V in it.combinations(C,2))
       T['low_edge_two_K7_representatives']+=len(rows)
    else:
       R=zero((j,set(map(tuple,r['edges']))) for j,r in enumerate(rows))
       cs=z['palettes'];assert len(cs)==len(R['remaining'])
       for r,c in zip(R['remaining'],cs):
          assert len(c)==r['n'] and all(type(v)==int and 0<=v<9 for v in c)
          assert all(c[u]!=c[v] for u,v in r['edges'])
       for k,v in R['counts'].items():T[k]+=v
       T['proper_nine_checks']+=len(cs)
 assert not D
 print(T)
 return dict(T)

if __name__=='__main__':
 from zero_cost_clean_lifts import census as zero
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args()
 q=verify();a.out.write_text(json.dumps(q,indent=2)+'\n')
