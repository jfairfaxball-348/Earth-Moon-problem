"""Factor exact donor projection through the three-block separators."""
from collections import Counter
import json
from pathlib import Path
import sys
C=Path(__file__).resolve().parent
h=json.loads((C/'sparse134-donor.json').read_text());E=set(map(tuple,h['edges']))
D=json.loads(Path(sys.argv[1]).read_text());F=set(map(tuple,D['edges']))
blocks=[set(range(11)),{2,*range(11,19)},{12,*range(19,29)}]
out=list(range(29,D['n']));q=[{u for u,v in F if v==j and u<29} for j in out]
n=len(out);fixed=dict(zip([0,1,4,5,6,7,8],range(7)))
G=[{u:{b if a==u else a for a,b in E if u in (a,b) and set((a,b))<=B}for u in B}for B in blocks]
B={u:sum(1<<i for i,S in enumerate(q)if u in S) for u in range(29)}
full=(1<<9)-1
def row(j,pin,ban,seam,lim=None):
    from subprocess import run
    N=G[j];k=n if lim is None else lim;U=sum(1<<u for u in set(N)-pin.keys())
    rows=[f'{k} {len(seam)} {U}', ' '.join(map(str,seam))]
    for u in range(29):
     rows.append(f'{sum(1<<v for v in N.get(u,()))} {full^ban.get(u,0)} {B[u]} {pin.get(u,-1)}')
    T=run([str(Path(__file__).resolve().parent/'local')],input='\n'.join(rows)+'\n',text=True,capture_output=True,check=True)
    X=Counter()
    for line in T.stdout.splitlines():
     z=list(map(int,line.split()));X[tuple(z[:len(seam)]),tuple(z[len(seam):-1])]=z[-1]
    return X

def solve():
 old={e for e in F if e[1]<29}; assert E<=old
 extra=old-E;assert (5,16)in extra and extra<={(5,16),(1,14),(0,14),(10,12),(0,11)}
 assert {e for e in F if e[0]>=29} in ({(29,30),(29,31),(30,31)}, {(29,30),(29,31),(30,31),(31,32),(32,33)})
 assert all(q[i]&blocks[2]<={12}for i in range(3,n))
 assert {e for e in E if not any(set(e)<=B for B in blocks)}=={(0,18),(11,21)}
 assert all(tuple(sorted((a,b)))in E for a in fixed for b in fixed if a<b)
 assert D['n'] in (33,34)
 assert (D['n']==33)==((31,32)not in F)
 R=[row(2,{12:0},{21:1<<i},(),3) for i in range(2)]
 R=[{p:m for (_,p),m in t.items()}for t in R]
 RT=list(map(lambda x:sum(x.values()),R));A=row(0,fixed,{},(0,2,10));K=Counter();er=0;before=0
 cache={}
 for ((a,b,t),one),x in A.items():
  key=(a,b,t if (10,12)in extra else -1)
  if key not in cache:
   bans={18:1<<a,16:1<<fixed[5]}
   if (1,14)in extra:bans[14]=1<<fixed[1]
   if (0,14)in extra:bans[14]=bans.get(14,0)|(1<<fixed[0])
   if (10,12)in extra:bans[12]=1<<t
   if (0,11)in extra:bans[11]=1<<fixed[0]
   cache[key]=row(1,{2:b},bans,(11,12))
  for ((c,d),two),y in cache[key].items():
   same=int(c==d);mult=x*y;before+=mult*RT[1-same]
   L=[full^(s|t)for s,t in zip(one,two)]
   if not L[3] or (n==5 and not L[4]):
    er+=mult*RT[1-same];continue
   if n==5:
    # x on the middle site needs an unequal color y at its end.
    Y=L[3] if L[4].bit_count()>=2 else L[3]&~L[4]
    if not Y:L[2]=0
    elif Y.bit_count()==1:L[2]&=~Y
   # Canonical free hue ranks via three membership bits.
   perm=[d]+([c] if not same else [])
   perm+=sorted((i for i in range(9)if i not in perm),key=lambda i:sum((L[j]>>i&1)<<j for j in range(3)))
   T=tuple(sum((L[j]>>v&1)<<i for i,v in enumerate(perm))for j in range(3))
   K[1-same,T]+=mult
 print('right signatures',list(map(len,R)),'left signatures',len(K),'old admissible',before,'isolated/path empty',er,flush=True)
 assert sum(RT[j]*z for (j,M),z in K.items())+er==before
 # Inner loop in a tiny C++ join. Both input files are printed in a reproducible order.
 for j,RR in enumerate(R):
  print('right',j,sum(RR.values()))
  Path('right'+str(j)).write_text(''.join(f'{u} {v} {w} {z}\n'for (u,v,w),z in sorted(RR.items())))
 Path('left').write_text(''.join(f'{j} {u} {v} {w} {z}\n'for (j,(u,v,w)),z in sorted(K.items())))
 Path('before').write_text(f'{before} {er}\n')

if __name__=='__main__':solve()
