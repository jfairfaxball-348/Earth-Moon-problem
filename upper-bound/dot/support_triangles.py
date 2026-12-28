# Read primary survivor list. For F order n and d degree-eight vertices, retain
# exactly four high neighbours per low vertex (all minimal supports are size 4).
# Then use the edge-contraction bound on each planar layer.
from joint_support import support
import sys
survivors=profiles=0
for line in sys.stdin:
 g=line.split()[0]
 h,e,a,m4,m5=support(g)
 assert not m5
 good=[]
 for p in line.split('profiles=')[1].strip().strip(',').split(','):
  n,d=map(int,p.split(':'));f=(7*n+d)//2
  slack=6*h-e-(12+f-2*n)
  assert 0<=slack<=1
  bad=[]
  for i in range(h):
   for j in range(i+1,h):
    if a[i]>>j&1 and not any((s>>i&1) and (s>>j&1) for s in m4):
     c=(a[i]&a[j]).bit_count()
     if c<2-slack:bad.append((i,j,c))
  if not bad:good.append(p);profiles+=1
  print(g,p,'slack',slack,'impossible high edges',bad)
 if good:survivors+=1
print('geometric survivors:',survivors,'profiles:',profiles)
