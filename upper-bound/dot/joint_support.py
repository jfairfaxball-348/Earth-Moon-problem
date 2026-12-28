import itertools
def read(g):
 n=ord(g[0])-63
 bits=[((ord(x)-63)>>(5-i))&1 for x in g[1:] for i in range(6)]
 adj=[0]*n;e=0
 for k,(a,b) in enumerate((a,b) for b in range(1,n) for a in range(b)):
  if bits[k]:adj[a]|=1<<b;adj[b]|=1<<a;e+=1
 return n,e,adj
def support(g):
 n,e,adj=read(g)
 masks=[sum(1<<i for i in s) for k in [4,5] for s in itertools.combinations(range(n),k)]
 def dfs(i,used,cols):
  nonlocal masks
  if i==n:
   masks=[s for s in masks if all(s&c for c in cols)]
   return
  for j in range(min(used+1,4)):
   if not adj[i]&cols[j]:
    cols[j]|=1<<i;dfs(i+1,max(j+1,used),cols);cols[j]^=1<<i
 dfs(0,0,[0]*4)
 m4=[s for s in masks if s.bit_count()==4]
 m5=[s for s in masks if s.bit_count()==5 and not any(s&t==t for t in m4)]
 return n,e,adj,m4,m5
def comps(total,count):
 if count==0:
  if total==0: yield ()
 elif count==1:yield (total,)
 else:
  for i in range(total+1):
   for c in comps(total-i,count-1):yield (i,)+c
def joint(g,nf,n8):
 h,e,adj,m4,m5=support(g)
 # Enumerate minimal support masks. At most q(B)-(12+eF-2nF) size-5 supports.
 ef=(7*nf+n8)//2;extra=6*h-e-12-ef+2*nf
 q=[6*u.bit_count()-sum((adj[i]&u).bit_count() for i in range(h) if u>>i&1)//2 for u in range(1<<h)]
 bound=[x+6*nf-12-ef for x in q]
 # Fast linear constraints: density all U iff cross-degree vector feasible.
 # Since F8 requires size4 and F7 may choose size4 or size5, only total size5 matters.
 # Enumerate total counts among size4 masks, with at most nF-n8 size5.
 for t in range(min(extra,nf-n8)+1):
  for c5 in comps(t,len(m5)):
   for c4 in comps(nf-t,len(m4)):
    deg=[sum(c for c,s in zip(c4+c5,m4+m5) if s>>i&1) for i in range(h)]
    # compute sum over subset via DP; early stop
    sums=[0]*(1<<h)
    for u in range(1,1<<h):
     j=(u&-u).bit_length()-1
     sums[u]=sums[u&(u-1)]+deg[j]
     if sums[u]>bound[u]:break
    else:return (c4,c5,deg)
 return None
if __name__=='__main__':
 import sys
 for line in sys.stdin:
  g=line.split()[0]
  n,e,adj,m4,m5=support(g)
  cliques=[s for s in m4 if sum((adj[i]&s).bit_count() for i in range(n) if s>>i&1)==12]
  assert not m5, (g,'unexpected minimal size-five support')
  print(g,'m4',m4,'minimal5',m5,'literal K4 masks',cliques,'implicit masks',[s for s in m4 if s not in cliques],flush=True)
  for p in line.split('profiles=')[1].strip().strip(',').split(','):
   nf,n8=map(int,p.split(':'))
   print(nf,n8,joint(g,nf,n8),flush=True)
