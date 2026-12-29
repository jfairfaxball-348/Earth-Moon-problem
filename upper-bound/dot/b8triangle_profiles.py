import itertools,collections
it=iter(open('/tmp/b8triangle_risks.in').read().split())
total=jobs=0
while True:
 try: g=int(next(it));n=int(next(it))
 except StopIteration:break
 risks={tuple(int(next(it)) for k in range(4)) for j in range(n)}
 cb=24-g.bit_count()
 d=[0]*8
 for i,(a,b) in enumerate(itertools.combinations(range(8),2)):
  if g>>i&1:d[a]+=1;d[b]+=1
 cols=[x for x in range(256) if x.bit_count()<=2 and x.bit_count()>=cb-12]
 # exact missing C column total; combinations with replacement
 exts=collections.defaultdict(list)
 for v in itertools.combinations_with_replacement(cols,3):
  exts[sum(x.bit_count() for x in v)].append(v)
 profiles=set()
 for r in risks:
  for x in exts[cb-sum(t.bit_count() for t in r)]:
   v=tuple(sorted(r+x))
   if v in profiles:continue
   W=[sum(t>>i&1 for t in v) for i in range(8)]
   if max(W)>5 or W.count(5)>1 or any(w+dd>8 for w,dd in zip(W,d)):continue
   profiles.add(v)
 res=[]
 for v in sorted(profiles):
  safe=False
  for r in set(itertools.combinations(v,4)):
   if r in risks:continue
   if any(sum(t>>i&1 for t in r)>2 for i in range(8)):continue
   safe=True;break
  if not safe:res.append(v)
 for v in res:print('JOB',g,cb,*v)
 print('GRAPH',g,'cb',cb,'risk',len(risks),'profiles',len(profiles),'jobs',len(res),flush=True)
 total+=len(profiles);jobs+=len(res)
print('TOTAL',total,jobs)
