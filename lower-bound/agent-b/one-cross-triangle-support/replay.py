"""Pure colour projection and exact local triangulation support screen."""
"""Pure finite colour projection and literal geometry scope checks."""
from pathlib import Path
import itertools as I,json

def e(a,b):return (a,b)if a<b else (b,a)
def pairs(V):return set(I.combinations(sorted(V),2))
def part(q):return tuple(list(dict.fromkeys(q)).index(u) for u in q)

def check_old_proof(d,E):
 A=set(range(14));J={int(k):v for k,v in d['Bmap'].items()}
 B=set(J.values());O={J[i] for i in range(17)};X=B-O
 shared=sorted(A&B);assert len(shared)==4 and set(shared)-X=={5}
 fa=[(p,a)for p,a,b in d['anchors']];fb=[(p,b)for p,a,b in d['anchors']]
 for u,v in fa:assert u in A and v in A
 for u,v in fb:assert u in X and v in O
 T=[({int(k):v for k,v in j.items()},tuple(ab))for j,ab in zip(d['maps'],d['anchors'])]
 ua,ub=d["cross"]; assert ua in A-B and ub in O-A and e(ua,ub) in E
 S=[];F0=set()
 for L,(p,a,b)in T:
  P=set(L.values());assert len(P)==12 and P&(A|B)=={p,a,b}
  assert (L[11],L[1],L[5])==(p,a,b)
  D={L[i]for i in [0,1,2,3,4,6,7,8,9,10]}
  q=b;u=p;Z={L[i]for i in range(5)};K=D-Z
  assert len(Z)==5 and len(K)==5
  assert pairs(D)-pairs(Z)<=E and all(sum(x in f for f in E&pairs(Z))==2 for x in Z)
  assert all(e(q,x)in E for x in D)
  assert {x for x in D|{q}if e(u,x)not in E}=={a,q}
  # The 8-chromatic inner palette makes the probe match one of a,q.
  # In any combined feasible state the two cap flags are complementary.
  assert e(a,q)in E
  S.append(P);F0|=E&pairs(P)
 assert not S[0]&S[1]
 EA=E&pairs(A);EB=E&pairs(B)
 assert E==EA|EB|F0|{e(ua,ub)}
 # Normalize A's real five-clique without losing any projected signature.
 K=set(range(6,11));R=[u for u in range(5)]+[5];P=[11,12,13];A1=set(A)
 assert pairs(K)<=EA and all(e(a,b)in EA for a,b in I.product(K,R))
 W={v:i for i,v in enumerate(sorted(K))}
 ask=set();allA=set()
 for w in I.product(range(5,9),repeat=len(R)):
  Q=W|dict(zip(R,w))
  if any(Q[u]==Q[v] for u,v in EA if u in Q and v in Q):continue
  L=[[j for j in range(9)if all(Q[u]!=j for u in Q if e(u,p)in EA)]for p in P]
  for z in I.product(*L):
   F=Q|dict(zip(P,z))
   if any(F[u]==F[v]for u,v in EA):continue
   a=part(tuple(F[u]for u in [*shared,ua]));b=tuple(F[u]==F[v]for u,v in fa)
   allA.add((a,b));ask.add((a,tuple(not t for t in b)))
 assert len(shared)==4 and len(X)==3 and not EB&pairs(X)
 B0=EB&pairs(O)
 assert all(B0&pairs(w)for w in I.combinations(sorted(O),3))
 def matching(U,H):
  if not U:yield H;return
  a=min(U)
  for b in U-{a}:
   if e(a,b)not in B0:yield from matching(U-{a,b},H+((a,b),))
 N={u:{v for v in O if e(u,v)in EB}for u in X};full=511
 # Each comparison cuts the available list to one name or its complement.
 # The q label is also shared, so group colors must agree and unequal groups
 # have different colors. Other labels may freely be renamed independently.
 Z=next(a for a in shared if a in O)
 count=0
 for u in O:
  for w in matching(O-{u},((u,),)):
   count+=1
   col={v:i for i,G in enumerate(w)for v in G}
   B0lists={u:full^sum(1<<j for j in {col[v]for v in N[u]})for u in X}
   for z,b in ask:
    C=B0lists.copy();C[Z]=1<<col[Z];C[ua]=full^(1<<col[ub])
    for k,(p,a)in enumerate(fb):
     v=1<<col[a]
     C[p]&=v if b[k]else full^v
    L=[511]*(max(z)+1)
    for u,j in zip([*shared,ua],z):L[j]&=C[u]
    if not all(L):continue
    # Hall on at most four classes, each uses a distinct hue.
    assert any((len(set().union(*({c for c in range(9)if l>>c&1}for l in f)))<len(f)) for r in range(2,len(L)+1)for f in I.combinations(L,r)),(z,b,w)
 assert count>0
 return len(allA),count

def edge_triangle_screen(d,E):
 n=d['n'];V=set(range(n));assert n==48 and len(E)==272
 blocks=[]
 for M,T in zip(d['maps'],d['anchors']):
  blocks.append((set(M.values())-set(T),set(T)))
 (P,A),(Q,B)=blocks
 assert all(not x&y for x,y in I.combinations([P,Q,A,B],2))
 N={u:set()for u in V}
 for u,v in E:N[u].add(v);N[v].add(u)
 for J,T in blocks:
  assert len(T)==3 and len(pairs(T)-E)>=2
  assert set.union(*(N[u]for u in J))<=J|T
 assert all(not N[u]&N[v]and v not in N[u]for u,v in I.product(P,Q))
 # In either augmented page exactly one exit from each private block;
 # both common neighbours of each exit must belong to the original graph.
 exits=[]
 for J,T in blocks:
  exits.append({e(u,v)for u,v in I.product(J,V-P-Q-T)if len(N[u]&N[v])>=2})
 assert all(exits)
 bins=[]
 for f,g in I.product(*exits):
  D={u:N[u].copy()for u in V}
  for a,b in [f,g]:D[a].add(b);D[b].add(a)
  bins.append({(u,v)for u,v in E if len(D[u]&D[v])<2})
 # A single literal edge is never supportable by any permitted augmentation,
 # so neither ownership can retain it.
 bad=set.intersection(*bins)
 assert bad
 return [len(q)for q in exits],sorted(bad)

def main():
 for d in json.loads(Path(__file__).with_name('graph.json').read_text()):
  n=d['n'];E=set(map(tuple,d['edges']));w=d['word10'];assert len(w)==n and set(w)==set(range(10))
  assert len(E)==len(d['edges'])and all(0<=a<b<n and w[a]!=w[b]for a,b in E)
  c,m=check_old_proof(d,E);L,B=edge_triangle_screen(d,E)
  print(n,len(E),'exact ten by',c,'A signatures and',m,'old matchings;',
        'allowed exit counts',L,'unsupported',B)
if __name__=='__main__':main()
