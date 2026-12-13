"""Pure rotation replay, exact alpha-two covering, and cap projection."""
from pathlib import Path
import itertools as I,json
def e(a,b):return tuple(sorted((a,b)))
def sphere(n,E,R):
 M=[set()for _ in range(n)]
 for a,b in E:M[a].add(b);M[b].add(a)
 assert len(R)==n and all(len(r)==len(set(r))and set(r)==M[u]for u,r in enumerate(R))
 U=set(range(n));D={(x,y)for a,b in E for x,y in [(a,b),(b,a)]}
 while U:
  u=min(U);W={u};Y=[u]
  for a in Y:
   for b in M[a]-W:W.add(b);Y.append(b)
  U-=W
  if len(W)==1:continue
  X={d for d in D if d[0] in W};m=len(X)//2;f=0
  while X:
   s=min(X);d=s;f+=1
   while d in X:
    X.remove(d);a,b=d;d=(b,R[b][(R[b].index(a)+1)%len(R[b])])
   assert d==s
  assert len(W)-m+f==2
def cover(U,k,G,blocks=()):
 if not U:
  if k==0:yield blocks
  return
 if not 0<k<=len(U)<=2*k:return
 a=min(U);R=U-{a}
 if len(U)<2*k:yield from cover(R,k-1,G,blocks+((a,),))
 for b in sorted(R&G[a]):yield from cover(R-{b},k-1,G,blocks+((a,b),))
def check(d):
 n=d['n'];V=set(range(n));F=set(map(tuple,d['edges']));B={p for p,a in d['flags']};W=V-B
 old={a:{b for b in W-{a}if e(a,b)not in F}for a in W}
 assert all((x,y)in F or (y,z)in F or (x,z)in F for x,y,z in I.combinations(sorted(W),3))
 assert next(cover(W,8,old),None)is None
 assert not any(e(a,b)in F for a,b in I.combinations(B,2))
 assert all(e(p,a)not in F and all(e(p,b)in F for b in old[a])for p,a in d['flags'])
 assert len({a for p,a in d['flags']})==len(B)
 Q=[set(map(tuple,r))for r in d['pages']]
 assert not Q[0]&Q[1] and Q[0]|Q[1]==F
 for p,r in zip(Q,d['rot']):sphere(n,p,r)
 Z={}
 for P in cover(W,9,old):
  w={u:i for i,K in enumerate(P)for u in K}
  D=[set(range(9))-{w[u]for u in W if e(p,u)in F}for p,a in d['flags']]
  for C in I.product(*D):
   t=tuple(int(v==w[a])for (_,a),v in zip(d['flags'],C))
   if t not in Z:Z[t]=[w.get(u,-1)if u in W else C[[p for p,a in d['flags']].index(u)]for u in range(n)]
 assert Z and all(sum(t)<=1 for t in Z)
 for w in Z.values():assert all(w[u]!=w[v]for u,v in F)
 return sorted(Z)
def main():
 for d in json.loads(Path(__file__).with_name('graph.json').read_text()):
  L=check(d)
  print(d['n'],len(d['edges']),d['flags'],[''.join(map(str,t))for t in L])
if __name__=='__main__':main()
