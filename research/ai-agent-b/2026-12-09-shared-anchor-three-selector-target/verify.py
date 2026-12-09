import json,itertools as I,collections
from pathlib import Path
p=Path(__file__).parent
K=lambda S:set(I.combinations(sorted(S),2))
F=[set(range(3+7*i,10+7*i)) for i in range(3)]
X=[3,10,17];Y=[4,11,18]
E=set.union(*(K({0,1,2}|S)-{(0,x),(1,y)} for S,x,y in zip(F,X,Y)))|K(X)|K(Y)
assert len(E)==129
C=list(range(3))+sum(([3+(j+i)%7 for j in range(7)]for i in range(3)),[])
assert all(C[a]!=C[b]for a,b in E)
assert not any(K(S)<=E for S in I.combinations(range(24),9))
assert K({1,2,5,6,7,8,9,3})<=E
# If <=9 colours, each ten-site shell must use one of its two
# missing pairs. All x_i have different colours, and all y_i have
# different colours. At most one 0=x_i and one 1=y_i cannot serve 3 shells.
classes=0;lowest={}
# z represents the selected shared roots and the six guarded sites.
# The other five vertices in each lobe are anonymous clique sites.
for z in I.product((False,True),repeat=9):
 a,b,t,*q=z
 c=a+b+t
 cross=sum(sum(q[j::2])*(sum(q[j::2])-1)//2 for j in range(2))
 for N in I.product(range(6),repeat=3):
  sizes=[N[i]+q[2*i]+q[2*i+1]for i in range(3)]
  n=c+sum(sizes)
  if n<3:continue
  m=cross+c*(c-1)//2
  for i,k in enumerate(sizes):m+=k*(k-1)//2+c*k-a*q[2*i]-b*q[2*i+1]
  classes+=1
  gap=6*n-12-m
  assert gap>=0
  lowest[n]=min(lowest.get(n,gap),gap)
print(classes,lowest)
q=json.loads((p/"24-129.json").read_text())
assert set(map(tuple,q["edges"]))==E and q["ten"]==C and q["n"]==24
assert {int(k):v for k,v in q["min_slack"].items()}==lowest
assert q["geometry"]=="NONBIPLANAR"
assert q["common"]==[0,1,2] and q["X"]==X and q["Y"]==Y
