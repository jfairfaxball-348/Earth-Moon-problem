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
 n=13;adj=[sum(1<<v for v in range(n) if tuple(sorted((u,v))) in E) for u in range(n)]
 cl6=[sum(1<<v for v in S) for S in I.combinations(range(n),6) if all(p in E for p in I.combinations(S,2))]
 if any(all(p in E for p in I.combinations(S,2)) for S in I.combinations(range(n),7)):return {'K7':True}
 ordv=sorted(range(n),key=lambda x:-adj[x].bit_count());C=[0]*7;parts=[]
 def rec(k,u):
  if k==n:parts.append(tuple(C));return
  v=ordv[k]
  for j in range(min(7,u+1)):
   if not adj[v]&C[j]:C[j]|=1<<v;rec(k+1,max(u,j+1));C[j]^=1<<v
 rec(0,0)
 if not parts:return {'not7col':True}
 eligible=[v for v in range(n) if adj[v].bit_count()<=7]
 hist=collections.Counter();bad=[]
 for k in [7,8]:
  for S in I.combinations(eligible,k):
   M=sum(1<<v for v in S)
   if any(c&M==c for c in cl6):continue
   val=min(sum(bool(p&M) for p in P) for P in parts)
   hist[(k,val)]+=1
   if val>6:bad.append(S)
 return {'partitions':len(parts),'hist':[(k,v,c) for (k,v),c in sorted(hist.items())],'bad':bad}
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
 json.dump(R,open('/tmp/j13_repair_results.json','w'))
