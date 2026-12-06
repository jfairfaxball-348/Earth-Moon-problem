"""Exact one-unit-deficient list factors when e(H)=60 and J has 18 edges."""
import argparse,collections,itertools as it,json
from pathlib import Path
from tail_support import clique,colour_general
from zero_cost_clean_lifts import census as covers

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

def candidates():
    T=collections.Counter();records=[];seen=set()
    for ix,Bs in enumerate(forest_shapes()):
       S=set().union(*(clique(B) for B in Bs));d=18-len(S)
       assert 2<=d<=7 and set().union(*Bs)==set(range(7,14)) and all(len(A&B)<=1 for A,B in it.combinations(Bs,2))
       C=component_masks(Bs)
       assert len(C)<=d-1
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
             L[14]=set(range(d-1))
             E=clique(range(7))|S|{(v,14) for v in N}|{(u,v) for v in L for u in range(7) if u not in L[v]}
             assert len(E)==60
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

def block_signatures():
 O={(h-1,h*(h-1)//2) for h in range(2,8)}|{(4,5),(6,7)}
 R=set()
 def visit(A,n,e,Z):
    if 11<=e<=16:R.add(tuple(Z))
    for i,(v,x) in enumerate(A):
       if n+v<=6 and e+x<=16:visit(A[i:],n+v,e+x,Z+[(v,x)])
 visit(sorted(O),0,0,[])
 assert R=={tuple(sorted((len(B)-1,len(clique(B))) for B in W if len(B)>1)) for W in forest_shapes()}

def main():
 block_signatures()
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args()
 q=candidates();print(q['stats']);print(collections.Counter(z['source'] for z in q['rows']))
 p=Path(__file__).parent
 Z=json.loads((p/'aliases.json').read_text())
 S=Z['shapes'];assert len(q['rows'])==len(Z['aliases'])==209 and len(S)==9
 assert {i for i,_ in Z['aliases']}==set(range(9))
 for row,(i,P) in zip(q['rows'],Z['aliases']):
    assert sorted(P)==list(range(15))
    assert sorted(tuple(sorted((P[u],P[v]))) for u,v in row['edges'])==list(map(tuple,S[i]['edges']))
 R=covers((i,set(map(tuple,r['edges']))) for i,r in enumerate(S))
 P=json.loads((p/'palettes.json').read_text());assert len(R['remaining'])==len(P)==46
 for row,C in zip(R['remaining'],P):
    assert len(C)==row['n'] and all(type(t)==int and 0<=t<9 for t in C)
    assert all(C[u]!=C[v] for u,v in row['edges'])
 print(R['counts']);print('46 remaining lifts properly nine-coloured')
 a.out.write_text(json.dumps(R,indent=2)+'\n')

if __name__=='__main__':main()
