# Independent verifier + transparent CNF generator for regular order-19 case.
# Input cuts.json maps each type partition to list of lazy clauses. Every cut is
# verified as a forbidden induced non-Gallai graph on degree-six vertices of F−T.
# No SAT library is needed to generate the CNF.
import itertools as it, json, sys, pathlib
N=20
E={p:k+1 for k,p in enumerate(it.combinations(range(N),2))}
inv={v:k for k,v in E.items()}
def v(i,j):return E[min(i,j),max(i,j)]
def non_gallai(adj):
 # Tarjan block enumeration (different from articulation-deletion recursion).
 n=len(adj);num=[0]*n;low=[0]*n;stack=[];count=0;bad=False
 def dfs(u,parent):
  nonlocal count,bad
  count+=1;num[u]=low[u]=count
  for w in adj[u]:
   if w==parent:continue
   if not num[w]:
    stack.append((u,w));dfs(w,u);low[u]=min(low[u],low[w])
    if low[w]>=num[u]:
     B=set()
     while True:
      e=stack.pop();B.update(e)
      if e==(u,w):break
     deg=[len(adj[i]&B) for i in B]
     if not (all(d==len(B)-1 for d in deg) or len(B)%2==1 and all(d==2 for d in deg)):bad=True
   elif num[w]<num[u]:stack.append((u,w));low[u]=min(low[u],num[w])
 for u in range(n):
  if not num[u]:dfs(u,-1)
 return bad
def verify_cut(cl):
 assert len(set(map(abs,cl)))==len(cl) and all(abs(x) in inv for x in cl)
 # The first three literals specify the triangle in Q.
 assert all(x<0 for x in cl[:3])
 T=sorted(set(i for x in cl[:3] for i in inv[-x]))
 assert len(T)==3 and set(cl[:3])=={-v(i,j) for i,j in it.combinations(T,2)}
 Fset=set(T);lits={abs(x):x for x in cl}
 S=sorted({u for x in cl[3:] for u in inv[abs(x)] if u not in Fset})
 assert S and len(S)<=8
 expect=set(cl[:3])
 for x in S:
  triple=[lits[v(x,t)] for t in T]
  assert sum(q<0 for q in triple)==1 # exactly one Q edge to T
  expect.update(triple)
 adj=[set() for _ in S]
 for i,j in it.combinations(range(len(S)),2):
  x=lits[v(S[i],S[j])];expect.add(x)
  # Negative clause literal negates Q presence -> F nonedge; positive -> F edge.
  if x>0:adj[i].add(j);adj[j].add(i)
 assert expect==set(cl)
 assert non_gallai(adj),('invalid Gallai witness',T,S,cl)
 return len(S)
def base(sizes,cuts):
 assert sorted(sizes,reverse=True)==list(sizes) and sum(sizes)==7 and all(0<=x<=4 for x in sizes)
 cls=[];top=190
 A=[[],[],[]];B=[[],[],[]];nxt=3
 for i,t in enumerate(sizes):
  A[i]=list(range(nxt,nxt+t));nxt+=t
  B[i]=list(range(nxt,nxt+t+1));nxt+=t+1
 for i,j in it.combinations(range(3),2):cls.append([v(i,j)])
 for i in range(3):
  for x in A[i]:
   for j in range(3):cls.append([v(x,j) if i==j else -v(x,j)])
  for x in B[i]:
   for j in range(3):cls.append([-v(x,j) if i==j else v(x,j)])
  for x in A[i]:
   for y in B[i]:cls.append([v(x,y)])
  for x,y in it.combinations(B[i],2):cls.append([-v(x,y)])
 # Transparent exact cardinality. s[p][j] means at least j true among
 # the first p of the 19 incident edges. Enforce recurrence
 # z <=> a OR (b AND x). j=0 true; p=0,j>0 false.
 for i in range(N):
  xs=[v(i,j) for j in range(N) if j!=i]
  s=[[top+1+13*p+j for j in range(13)] for p in range(20)];top+=20*13
  for p in range(20):cls.append([s[p][0]])
  for j in range(1,13):cls.append([-s[0][j]])
  for p,x in enumerate(xs,1):
   for j in range(1,13):
    z,a,b=s[p][j],s[p-1][j],s[p-1][j-1]
    cls.extend([[-a,z],[-b,-x,z],[-z,a,b],[-z,a,x]])
  cls.extend([[s[19][11]],[-s[19][12]]])
 for W in it.combinations(range(N),4):
  cls.append([-v(i,j) for i,j in it.combinations(W,2)])
  for t in W:
   U=[i for i in W if i!=t]
   cls.append([-v(i,j) for i,j in it.combinations(U,2)]+[v(t,i) for i in U])
 for W in it.combinations(range(N),7):cls.append([v(i,j) for i,j in it.combinations(W,2)])
 hist={}
 for cl in cuts:
  k=verify_cut(cl);hist[k]=hist.get(k,0)+1;cls.append(cl)
 return top,cls,hist
def main():
 data=json.load(open(sys.argv[1]));outdir=pathlib.Path(sys.argv[2]);outdir.mkdir(exist_ok=True)
 expected={''.join(map(str,x)) for x in it.product(range(5),repeat=3) if sum(x)==7 and tuple(sorted(x,reverse=True))==x}
 assert set(data)==expected
 for tag,cuts in sorted(data.items()):
  top,cls,hist=base(list(map(int,tag)),cuts)
  p=outdir/(tag+'.cnf')
  with p.open('w') as f:
   f.write(f'p cnf {top} {len(cls)}\n')
   for cl in cls:f.write(' '.join(map(str,cl))+' 0\n')
  print(tag,'verified cuts',len(cuts),'witness sizes',hist,'vars',top,'clauses',len(cls))
if __name__=='__main__':main()
