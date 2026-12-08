import gzip,json,itertools as it,sys
def e(a,b):return tuple(sorted((a,b)))
def es(U):return set(map(tuple,U))
def K(V):return set(it.combinations(sorted(V),2))
def joinpent(V,E,k):
 A={v for v in V if sum(v in f for f in E)==len(V)-1};C=V-A
 assert len(A)==k and len(C)==5 and E==K(A)|{e(a,b)for a,b in it.product(A,C)}|E&K(C)
 assert all(sum(u in f for f in E&K(C))==2 for u in C)
def planar(n,P,R):
 T={(a,b)for a,S in enumerate(R)for b in S};assert len(T)==2*len(P) and {e(*f)for f in T}==P
 assert len(R)==n and all(len(S)==len(set(S))and all(a in R[b]for b in S)for a,S in enumerate(R))
 z=sum(not S for S in R)
 while T:
  a,b=s=min(T)
  while (a,b)in T:
   T.remove((a,b));S=R[b];a,b=b,S[(S.index(a)+1)%len(S)]
  assert (a,b)==s;z+=1
 c=0;V=set(range(n))
 while V:
  A=[V.pop()];c+=1
  for u in A:
   for v in set(R[u])&V:V.remove(v);A.append(v)
 assert n-len(P)+z==2*c
def score(N,E,bags,par):
 ch=[[]for _ in bags]
 for j,p in enumerate(par):
  if p>=0:ch[p].append(j)
 def rec(i):
  U=sorted(bags[i]);over=set()if par[i]<0 else bags[i]&bags[par[i]]
  own=E&K(U)-K(over);du=[x for x in U if x not in over]
  children=[(sorted(bags[j]&bags[i]),rec(j))for j in ch[i]]
  best={}
  for m in range(1<<len(U)):
   S={v for j,v in enumerate(U)if m>>j&1}
   C=len(S-over);z=sum(u in S and v in S for u,v in own)-6*C
   cells={min(3,C):z}
   for boundary,f in children:
    k=tuple(v for v in boundary if v in S);Z0=f[k]
    Y={}
    for a,w in cells.items():
     for b,x in Z0.items():
      c=min(a+b,3);Y[c]=max(Y.get(c,-99999),w+x)
    cells=Y
   key=tuple(sorted(S&over));D=best.setdefault(key,{})
   for k,w in cells.items():D[k]=max(D.get(k,-99999),w)
  return best
 # Verify all edges are covered; occurrence bags have connected support.
 for u in range(N):
  nodes=[i for i,U in enumerate(bags)if u in U];assert nodes
  assert sum(par[x] not in nodes for x in nodes)==1
 assert set.union(*(E&K(U)for U in bags))==E
 return rec(0)[()][3]

Z=json.load(open(sys.argv[1]));a=Z['target'];b=Z['native'];E=es(a['edges']);I={u:i for i,u in enumerate(Z['old'])}
K0={(5,6),(7,8),(9,10),(6,9)}
F=K(range(11))-K0
assert E&K(range(11))==F==es(a['frame']['edges'])
assert not any(K(G)<=K0 for G in it.combinations(range(5,11),3))
blocked={e(x,y)for x,y in a['pairs']};assert blocked<K0
assert all(len(set(i+j))<4 for i,j in it.combinations(sorted(K0-blocked),2))
# 5 colours on the clique leave 4 for the six ports. Each colour
# class has size at most two, so two disjoint port nonedges must match.
# The unblocked pairs intersect; therefore at least one blocked pair matches.
def donor(E,M):
 D={M[i]for i in range(31)};assert len(D)==31 and len(E&K(D))==148
 f=lambda u:M[I[u]]
 O={f(u)for u in [47,*range(49,59)]};seams=[(59,69,50,54),(69,79,47,58)]
 joinpent(O,E&K(O)|{e(f(u),f(v))for l,h,u,v in seams},6)
 for l,h,u,v in seams:
  J={f(w)for w in range(l,h)}
  joinpent(J,E&K(J),5)
  assert all(sum(e(w,f(t))in E for t in [u,v])==1 for w in J)
 return D
for M,(q,r),p in zip(a['maps'],a['pairs'],a['anchors'],strict=True):
 M={int(u):v for u,v in M.items()};D=donor(E,M)
 assert M[31]==q and M[32]==r and D&set(range(11))=={p}
 assert all({e(v,q),e(v,r)}&E for v in D)
 # The source K6 + adjacent rim pair survives its two actual old cuts.
 real=lambda u:M[I[u]]
 assert K([real(u)for u in (49,50,51,52,53,47,56,57)])<=E
 # A matched pair would now remove a hue from every vertex of a
 # rank-nine donor, contradiction.
w=a['ten'];n=a['n'];assert len(w)==n and all(0<=c<10 for c in w)and all(w[u]!=w[v]for u,v in E)
assert score(n,E,list(map(set,a['bags'])),a['parents'])==a['score']==-15
P=list(map(es,b['pages']));J=es(b['edges']);n=b['n'];assert P[0]|P[1]==J and not P[0]&P[1] and J&K(range(11))==F
for W,R in zip(P,b['rotations'],strict=True):planar(n,W,R)
for u in b['arms']:
 M={int(x):u['map'][str(y)]for x,y in u['mapping'].items()};D=donor(J,M)
 assert D==set(u['actual_donor'])
 assert {v for v in D if {e(u['q'],v),e(u['r'],v)}.isdisjoint(J)}==set(u['actual_missing']) and len(u['actual_missing'])==4
w=b['nine'];assert len(w)==n and all(0<=c<9 for c in w)and all(w[u]!=w[v]for u,v in J)
print('exact 71/407, inherited score -15, anchors',a['anchors'])
if a['anchors'][0]!=a['anchors'][1]:
 print('original distinct-anchor architecture ruled out by the 51-edge frame cut lemma')
else:
 print('common anchor passes this necessary cut test only; geometry open')
