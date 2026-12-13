"""Independent exact nine-colour replay for five actual common-root hole gates."""
from pathlib import Path
from itertools import combinations,product
import base64,gzip,json
from rotcheck import e,planar_rotation
P=Path(__file__).parent
def chart(z):
 n=z['n'];Q=[set(map(tuple,p))for p in z['pages']]
 assert len(Q)==2 and not Q[0]&Q[1] and all(0<=u<v<n for u,v in Q[0]|Q[1])
 for p,R in zip(Q,z['rot']):planar_rotation(n,p,R)
 return Q
def ok(n,F,w):
 return len(w)==n and all(0<=c<9 for c in w)and all(w[u]!=w[v]for u,v in F)
def mask(w,J):return sum((w[u]==w[v])<<i for i,(u,v) in enumerate(J))
def words(n,F,J):
 old=set(range(11));H={f for f in F if set(f)<=old}
 U={u for u in old if all(u==v or e(u,v)in H for v in old)}
 V=old-U;assert len(U)==6 and len(V)==5 and len(H)==50
 assert all(sum(u in f for f in H if set(f)<=V)==2 for u in V)
 # Thus the old graph is exactly K6 joined to C5. All proper nine-words
 # can be normalized by naming the six hub colours 0..5.
 A={}
 for q in product(range(6,9),repeat=5):
  W=dict(zip(sorted(U),range(6)))|dict(zip(sorted(V),q))
  if not all(W[u]!=W[v]for u,v in H):continue
  Z=[sorted(set(range(9))-{W[v]for v in old if e(u,v)in F})for u in range(11,n)]
  for r in product(*Z):
   w=[W[u]for u in range(11)]+list(r)
   if ok(n,F,w):A.setdefault(mask(w,J),w)
 return A
def run(item):
 d=item['graph'];Q=chart(d);F=set.union(*Q);n=d['n'];J=item['flags'];A=words(n,F,J)
 assert set(A)==set(item['masks'])
 for k,w in A.items():assert ok(n,F,w)and mask(w,J)==k
 for h,g,R in item.get('slots',[]):planar_rotation(n,Q[h]|{tuple(g)},R)
 for label,w in item.get('test_words',[]):assert ok(n,F,w)and mask(w,J)==label
 print(item['description'],n,len(F),sorted(A))
if __name__=='__main__':
 data=json.loads(gzip.decompress(base64.b64decode((P/'cert.b64').read_bytes())))
 for d in data:run(d)
