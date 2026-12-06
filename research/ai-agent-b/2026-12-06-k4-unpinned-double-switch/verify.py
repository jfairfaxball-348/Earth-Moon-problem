"""Check literal linking cuts and palette coverage for up to two new edges."""
import argparse,collections,gzip,itertools as I,json
from pathlib import Path

def edge(u,v):return min(u,v),max(u,v)
def clique(A):return set(I.combinations(sorted(A),2))

def linking(E,r):
 F=set(map(tuple,r['edges']));assert F<=E
 h=r['linking'];a=h['a'];Y=set(h['Y']);C={int(x) for x in h['merged_cliques']}
 assert len(Y)==8 and a not in Y and clique(Y)<=F and C=={x for x in Y if edge(a,x) not in F} and C
 for c,Q in h['merged_cliques'].items():
    c=int(c);Q=set(Q);assert len(Q)==8 and not Q&(Y|{a}) and clique(Q)<=F
    assert all(edge(a,v) in F or edge(c,v) in F for v in Q)
 return F

def bits(a):
 while a:
    b=a&-a;a^=b;yield b

def cover(q):
 n=q['n'];E={tuple(x) for x in q['edges']};U=sorted(clique(range(n))-E)
 S=tuple(linking(E,f) for f in q['proofs'])
 E0=sorted(E);A={e:1<<i for i,e in enumerate(E0)}
 index=collections.defaultdict(set);stats=collections.Counter();C=[]
 for p in q['palettes']:
    assert len(p)==n and all(type(x)==int and 0<=x<9 for x in p)
    old=sum(A[u,v] for u,v in E0 if p[u]==p[v])
    new=sum(1<<i for i,(u,v) in enumerate(U) if p[u]==p[v])
    if old.bit_count()<=2:index[old].add(new)
 M=(1<<len(U))-1
 for r in (0,1,2):
    for D in I.combinations(E0,r):
       on=set(D)
       if any(not on&F for F in S):
          stats['linking_excluded']+=1;continue
       stats['eligible_deletions']+=1
       O={m for i in range(r+1) for d in I.combinations(D,i) for m in index[sum(A[e] for e in d)]}
       if not O:C.append(dict(removed=D,possible_additions=[]));continue
       z=min(O,key=int.bit_count)
       if not z:continue
       for a in bits(z):
          stats['addition_branches']+=1
          W=[m for m in O if not m&a]
          if not W:
             C.append(dict(removed=D,possible_additions=[U[a.bit_length()-1]]));break
          f=M
          for m in W:
             f&=m
             if not f:break
          if f:
             b=f&-f
             C.append(dict(removed=D,possible_additions=[U[a.bit_length()-1],U[b.bit_length()-1]]));break
 return stats,C

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('evidence',type=Path);p.add_argument('--require-closed',action='store_true');a=p.parse_args()
 if a.evidence.suffix=='.gz':
    with gzip.open(a.evidence,'rt') as f:q=json.load(f)
 else:q=json.loads(a.evidence.read_text())
 s,c=cover(q);print(s);print(len(c),'potential edit patterns not covered',c[:4])
 if a.require_closed:assert not c
