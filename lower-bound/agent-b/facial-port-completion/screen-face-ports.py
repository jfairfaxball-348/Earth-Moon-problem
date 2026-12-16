"""Fixed-disk completion rules and finite replays for four and five cyclic ports."""
from itertools import combinations,permutations,product
P=set(combinations(range(4),2))
def RGS(n):
 if not n:yield ();return
 for q in RGS(n-1):
  for x in range(2+max(q,default=-1)):yield q+(x,)
def cross(a,b,O):
 if set(a)&set(b):return False
 i,j=sorted(O.index(v)for v in a)
 return sum(i<O.index(v)<j for v in b)==1
def planar(F,O):return not any(cross(e,f,O)for e,f in combinations(F,2))
def forests(w):
 I=list(sorted(e for e in P if w[e[0]]==w[e[1]]))
 for T in combinations(I,4-len(set(w))):
  c=list(range(4))
  for a,b in T:
   t=c[a];z=c[b];c=[z if k==t else k for k in c]
  if all((w[i]==w[j])==(c[i]==c[j])for i,j in P):yield T
def certify(E,w,orders):
 needed=[]
 for a,b in combinations(sorted(set(w)),2):
  C=[e for e in sorted(P)if {w[e[0]],w[e[1]]}=={a,b}]
  if not E.intersection(C):needed.append(C)
 for T,U in product(forests(w),repeat=2):
  if not planar(T,orders[0]) or not planar(U,orders[1]):continue
  F=[set(T),set(U)]
  def walk(j):
   if j==len(needed):return True
   for e,i in product(needed[j],range(2)):
    if any(cross(e,f,orders[i])for f in F[i]):continue
    F[i].add(e)
    if walk(j+1):return True
    F[i].remove(e)
   return False
  if walk(0):return F
 return None
def rule(E,w,O):
 C=[[v for v in range(4)if w[v]==i]for i in sorted(set(w))]
 C.sort(key=len);S=tuple(map(len,C))
 if S==(1,1,2):
  a=tuple(sorted(C[0]+C[1]))
  return a in E or not all(cross(a,C[2],o)for o in O)
 if S==(2,2):return not any(cross(*C,o)for o in O)
 return True
if __name__=='__main__':
 c=0;reject=0
 for O1 in permutations(range(1,4)):
  O=((0,1,2,3),(0,*O1))
  for w in RGS(4):
   M=sorted(e for e in P if w[e[0]]!=w[e[1]])
   for k in range(len(M)+1):
    for e in combinations(M,k):
     a=certify(set(e),w,O) is not None;b=rule(set(e),w,O)
     assert a==b,(a,b,e,w,O)
     c+=1;reject+=not a
 print('Replayed',c,'edge/pattern/order cases;',reject,'genuine chord-scheme exceptions.')

def distinct5(E,O):
 """Return added chords or None. O lists the ports in cyclic order on both pages."""
 all_pairs=list(combinations(sorted(O[0]),2))
 assert len(all_pairs)==10 and set(O[0])==set(O[1])
 S=sorted(set(all_pairs)-set(E));n=len(S);bits=(1<<n)-1
 X,Y=[[((1<<i)|(1<<j))for i,j in combinations(range(n),2)if cross(S[i],S[j],o)]for o in O]
 for mask in range(bits+1):
  if any((mask&t)==t for t in X):continue
  q=bits^mask
  if any((q&t)==t for t in Y):continue
  return [{e for i,e in enumerate(S)if bool(mask>>i&1)==(k==0)}for k in range(2)]
def prediction5(E,O):
 o=O[0];i=O[1].index(o[0]);p=O[1][i:]+O[1][:i]
 same=tuple(p)in (tuple(o),tuple(o[:1])+tuple(reversed(o[1:])))
 boundary={tuple(sorted((v,o[(i+1)%5])))for i,v in enumerate(o)}
 return not same or bool(set(E)-boundary)

if __name__=='__main__':
 V=(0,1,2,3,4);pairs=list(combinations(V,2));nc=0;reject=0
 for p in permutations(range(1,5)):
  if p[0]>p[-1]:continue
  O=(V,(0,*p))
  for m in range(1024):
   E={e for i,e in enumerate(pairs)if m>>i&1}
   T=distinct5(E,O);b=prediction5(E,O)
   assert (T is not None)==b,(E,O,T)
   if T is not None:
    assert not(T[0]&T[1]) and T[0]|T[1]==set(pairs)-E
    assert all(planar(S,O[i])for i,S in enumerate(T))
   nc+=1;reject+=not b
 print('Replayed',nc,'five-port distinct cases;',reject,'obstructions to the chord scheme.')
