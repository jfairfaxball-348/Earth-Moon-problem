import itertools as I, json,collections
def read(g):
 n=ord(g[0])-63;bits=[((ord(x)-63)>>(5-i))&1 for x in g[1:] for i in range(6)]
 return n,{p for k,p in enumerate((a,b) for b in range(1,n) for a in range(b)) if bits[k]}
def graph43():
 A=range(4);B=range(4,7);C=range(8,11);D=(11,12);w=(7,)
 E=set()
 for X in [A,B,C,D]:E.update(I.combinations(X,2))
 for X,Y in [(A,D),(A,w),(B,C),(B,w),(C,D)]:E.update(tuple(sorted((a,b))) for a in X for b in Y)
 return E
def check(E):
 n=13;allv=(1<<n)-1;adj=[sum(1<<v for v in range(n) if tuple(sorted((u,v))) in E) for u in range(n)]
 indep=[False]*(1<<n);indep[0]=True;chi=[0]*(1<<n);cl6=[]
 for U in range(1,1<<n):
  v=(U&-U).bit_length()-1;W=U^(1<<v);indep[U]=indep[W] and not (adj[v]&W)
  # independent class containing v, then dynamic chromatic number of rest
  R=W&~adj[v];z=R;lo=n
  while True:
   if indep[z]:lo=min(lo,1+chi[W^z])
   if not z:break
   z=(z-1)&R
  chi[U]=lo
  if U.bit_count()==6 and all(adj[i]&U==U^(1<<i) for i in range(n) if U>>i&1):cl6.append(U)
 if chi[allv]>7:return {'not7col':True}
 if any(all(adj[i]&U==U^(1<<i) for i in range(n) if U>>i&1) for U in range(1<<n) if U.bit_count()==7):return {'K7':True}
 # masks T which can constitute an entire seventh colour class, leaving 6-colourable graph
 seventh=[T for T in range(1,1<<n) if indep[T] and chi[allv^T]<=6]
 eligible=[v for v in range(n) if adj[v].bit_count()<=7];hist=collections.Counter();bad=[]
 for k in [7,8]:
  for S in I.combinations(eligible,k):
   M=sum(1<<v for v in S)
   if any(c&M==c for c in cl6):continue
   hist[k]+=1
   if not any(T&M==0 for T in seventh):bad.append(S)
 return {'sets':sorted(hist.items()),'bad':bad}
if __name__=='__main__':
 E=graph43();deg=collections.Counter(v for p in E for v in p);cases=[('J43',E)]
 for a,b in I.combinations(range(13),2):
  if (a,b) not in E and deg[a]<8 and deg[b]<8:cases.append((f'J43+{a},{b}',E|{(a,b)}))
 for g in open('/tmp/j13e44_45.unique'):
  g=g.strip();n,E0=read(g)
  if len(E0)==44:cases.append((g,E0))
 R=[]
 for name,E in cases:
  C=check(E);C['name']=name;R.append(C);print(name,C,flush=True)
 json.dump(R,open('/tmp/j13_repair_alt_results.json','w'))
