from terminal9 import *
def partitions(D):
 E=[(i,j)for i,j in I.combinations(range(N),2)if D[i]>>j&1]
 for(u,v),(x,y)in I.combinations(E,2):
  if len({u,v,x,y})==4:yield [(u,v),(x,y)]+[(i,)for i in range(N)if i not in (u,v,x,y)]
 for t in I.combinations(range(N),3):
  if all(D[u]>>v&1 for u,v in I.combinations(t,2)):yield [t]+[(i,)for i in range(N)if i not in t]
def safe(D,H):
 f=[D[i].bit_count()-1+(H>>i&1)for i in range(N)] # 7-dS+h = dD-1+h (N9)
 assert min(f)>=0
 for P in partitions(D):
  L=[max(0,7-sum(f[i]for i in p))for p in P]
  s=sorted(L)
  if all(v>=k for k,v in enumerate(s,1)):return P
 return None
C=collections.Counter();out=[]
for l in open('/tmp/terminal9cases.jsonl'):
 d=json.loads(l);D=decode(d['g']);safeH={H:quick for H in d['H']if (quick:=safe(D,H))}
 P=[p for p in d['P']if not set(p)&set(safeH)]
 C['quick_flags']+=len(safeH);C['quick_pairs']+=len(d['P'])-len(P)
 if P:
  H=sorted(set(x for p in P for x in p));out.append(dict(g=d['g'],H=H,P=P));C['remaining_graphs']+=1;C['remaining_flags']+=len(H);C['remaining_pairs']+=len(P)
 else:C['closed_graphs']+=1
 for H,P0 in safeH.items():pass
print(C,file=sys.stderr)
for d in out:print(json.dumps(d))
