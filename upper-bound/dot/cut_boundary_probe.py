"""Targeted finite boundary augmentation probe for nontrivial 10/11-edge cuts.
Not an enumeration of graph orders and not a proof of full cut lemma.
Weights count cut incidences, all candidate graphs have <=11 boundary endpoints.
"""
import random,itertools,math,collections,time,json
rng=random.Random(42026)
def probe(w,B,r,limit=200000):
 n=len(w);pairs=list(itertools.combinations(range(n),2));pi={e:i for i,e in enumerate(pairs)}
 W=[0]*(1<<n);adj=[0]*n
 for e,(a,b) in enumerate(pairs):
  if B>>e&1:adj[a]|=1<<b;adj[b]|=1<<a
 dom=[]
 for m in range(1,1<<n):
  b=(m&-m).bit_length()-1
  W[m]=W[m^(1<<b)]+w[b]
  if W[m]>=7 and all(not(adj[a]&m) for a in range(n) if m>>a&1):
   if all(W[m^(1<<a)]<7 for a in range(n) if m>>a&1):
    es=0
    for e,(a,b) in enumerate(pairs):
     if m>>a&1 and m>>b&1:es|=1<<e
    dom.append(es)
 if not dom:return None,0
 # degree capacities and clique hazard: only augmented endpoints in a hypothesized K8 matter.
 nodes=0;memo=set();deg=[0]*n;Eadj=[0]*n
 def hazard(A):
  ends=[a for a in range(n) if deg[a]]
  for k in range(3,min(8,len(ends))+1):
   for V in itertools.combinations(ends,k):
    m=sum(1<<a for a in V)
    if any((Eadj[a]&m).bit_count()<w[a]-1 for a in V):continue
    if sum((Eadj[a]&m).bit_count() for a in V)<4:continue
    if all(((adj[a]|Eadj[a])&m).bit_count()==k-1 for a in V):return True
  return False
 def rec(A):
  nonlocal nodes
  nodes+=1
  if nodes>limit:raise TimeoutError
  if A in memo:return False
  memo.add(A)
  if hazard(A):return False
  rem=[s for s in dom if not(A&s)]
  if not rem:return A
  if A.bit_count()>=r-6:return False
  avail=0
  for e,(a,b) in enumerate(pairs):
   if not ((A|B)>>e&1) and deg[a]<w[a] and deg[b]<w[b]:avail|=1<<e
  D=min((s&avail for s in rem),key=int.bit_count)
  while D:
   q=(D&-D).bit_length()-1;D^=1<<q;a,b=pairs[q]
   deg[a]+=1;deg[b]+=1;Eadj[a]|=1<<b;Eadj[b]|=1<<a
   z=rec(A|(1<<q))
   deg[a]-=1;deg[b]-=1;Eadj[a]^=1<<b;Eadj[b]^=1<<a
   if z is not False:return z
  return False
 try:return rec(0),nodes
 except TimeoutError:return 'LIMIT',nodes
def generate(r):
 # force independent set D with weight >= 7, then random outside interactions.
 W=rng.randrange(7,r+1);O=r-W
 def part(n):
  a=[]
  while n:
   k=rng.randrange(1,min(6,(r+1)//2,n)+1) if rng.random()<.65 else 1
   a.append(k);n-=k
  return a
 d=part(W);out=part(O);w=d+out;n=len(w);B=0;p=rng.random()*.8
 for e,(a,b) in enumerate(itertools.combinations(range(n),2)):
  if b>=len(d) and rng.random()<p:B|=1<<e
 return w,B
if __name__=='__main__':
 n=0;bad=collections.Counter();examples=[];limits=0;t=time.time()
 for i in range(20000):
  r=10+i%2;w,B=generate(r)
  a,nodes=probe(w,B,r)
  n+=1
  if a is False:
   B_edges=[e for k,e in enumerate(itertools.combinations(range(len(w)),2)) if B>>k&1]
   key=(r,tuple(sorted(w,reverse=True)))
   bad[key]+=1
   if len(examples)<100 and bad[key]<=2:examples.append((r,w,B_edges,nodes))
  elif a=='LIMIT':limits+=1
  if (i+1)%1000==0:
   print(i+1,'bad',sum(bad.values()),'limits',limits,'seconds',round(time.time()-t,1),flush=True)
   open('/tmp/cut_boundary_probe_examples.json','w').write(json.dumps(examples))
 print('BAD WEIGHT PATTERNS',bad,'LIMITS',limits)
