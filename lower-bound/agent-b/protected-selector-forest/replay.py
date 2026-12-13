"""Pure replay of the compact selector exterior-path obstruction."""
from pathlib import Path
import collections,itertools as I,json
def e(a,b):return tuple(sorted((a,b)))
def kappa(s):
 n=s.bit_count()
 return 0 if n<=1 else 1 if n==2 else 3*n-6
def parts(n,m):
 V=(1<<n)-1;P={}
 def add(t):
  c=sum(kappa(s)for s in t)
  if c+3*n-6>=m:P.setdefault(c,set()).add(tuple(sorted(t)))
 add((V,))
 for a in range(1,V,2):add((a,V^a))
 for a,b in I.combinations(range(n),2):
  s=1<<a;t=1<<b;add((s,t,V^s^t))
 for a in range(n):
  for b,c in I.combinations([u for u in range(n)if u!=a],2):
   s=1<<a;t=(1<<b)|(1<<c);add((s,t,V^s^t))
 return P
def core_is_nonplanar(E):
 H={}
 for u,v in E:H.setdefault(u,set()).add(v);H.setdefault(v,set()).add(u)
 for x in list(H):
  if len(H[x])!=2:continue
  a,b=H.pop(x);H[a].remove(x);H[b].remove(x)
  if b in H[a]:return False
  H[a].add(b);H[b].add(a)
 if len(H)==5:return all(len(s)==4 for s in H.values())
 if len(H)==6 and all(len(s)==3 for s in H.values()):
  v=min(H);A=H[v];B=set(H)-A
  return all(H[u]==B for u in A)
 return False
def cap_cases(d,ask,reject):
 V=list(range(d['n']));E={tuple(f)for f in d['edges']};n=min(p for p,a in d['flags'])
 G={f for f in E if f[1]<n};F=E-G;G0=sorted(G)
 assert all(u<n<=v for u,v in F)
 # Sum of component deficits c(s)=3s−kappa(s) across both sheets is at most 20.
 # One sheet costs at least 6, so either sheet costs at most 14.
 # For n>=16, possible component patterns are 1, 2, or three of
 # sizes (1,1,n−2)/(1,2,n−3); four cost at least 15.
 assert n>=16 and 6*n-len(G)<=20
 group=parts(n,len(G));C=collections.Counter()
 def idx(t):
  B=[0]*n
  for j,s in enumerate(t):
   for v in range(n):
    if s>>v&1:B[v]=j
  return B
 for x,y in I.combinations_with_replacement(sorted(group),2):
  if x+y<len(G):continue
  for t,s in I.product(sorted(group[x]),sorted(group[y])):
   if x==y and t>s:continue
   A,B=idx(t),idx(s);H=[set(),set()]
   for u,v in G0:
    a=A[u]==A[v];b=B[u]==B[v]
    if not(a or b):C['old-edge conflict']+=1;break
    if a!=b:H[int(b)].add((u,v))
   else:
    wrong=False
    for p,z in ask:
     for u,v in F:
      if v!=p:continue
      a=A[z]!=A[u];b=B[z]!=B[u]
      if not(a or b):wrong=True;break
      if a!=b:H[int(b)].add((u,v))
     if wrong:break
    if wrong:C['no quiet owner for contact']+=1;continue
    if reject(H):C['forced Kuratowski']+=1;continue
    C['survives necessary topology']+=1
 return dict(C)
def selectors(D):
 for d in D:
  F=set(map(tuple,d['edges']));p=d['root'];N=d['effective'];n=d['n']
  assert all(e(p,a)not in F for a in N)
  for a in N:
   E=F|{e(p,a)}
   if n==16:
    # Every restoration overfills the same literal 13-set (not just the rim comparison).
    assert any(len(E&set(I.combinations(Q,2)))>=67 for Q in I.combinations(range(n),13))
   else:
    # Paper 124 Theorem 4.1: the unique 12/60 biplanar graph has no universal vertex.
    assert any(len(H)==60 and any(sum(u in f for f in H)==11 for u in Q)
               for Q in I.combinations(range(n),12) if (H:=E&set(I.combinations(Q,2))))
def quotient_bound(d):
 n=min(p for p,_ in d['flags']);V=set(range(n))
 E={tuple(f)for f in d['edges']};D={f for f in E if f[1]<n}
 assert all(D&set(I.combinations(L,2))for L in I.combinations(sorted(V),3))
 anchors=[a for _,a in d['flags']];assert len(set(anchors))==len(anchors)
 for p,a in d['flags']:
  assert all(e(a,u)in D or e(p,u)in E for u in V-{a})
  assert e(p,a) not in E
 D|={e(a,u)for a in anchors[:2]for u in V-{a}}
 universal={u for u in V if all(e(u,v)in D for v in V-{u})}
 assert len(universal)+(len(V)-len(universal)+1)//2>=10
def main():
 D=json.loads(Path(__file__).with_name('graph.json').read_text())
 selectors(D['selectors']);checks=[]
 L=[set(map(tuple,E))for E in D['kur']];assert all(core_is_nonplanar(q)for q in L)
 for d in D['caps']:
  quotient_bound(d)
  C=cap_cases(d,d['flags'] if d['n']==20 else d['flags'][:2],lambda H:any(M<=h for M in L for h in H))
  assert C.get('survives necessary topology',0)==0
  print(d['n'],len(d['edges']),C)
 print('all seven stock comparison restorations fail; no literal mixed-network split')
if __name__=='__main__':main()
