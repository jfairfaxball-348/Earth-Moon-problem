# Source-board replay routines from Agent A, commit 730c596440311f6ac48e581443ee5772d42928cc.
import gzip,json,itertools as I
def e(a,b):return (a,b)if a<b else(b,a)
def pairs(S):return {e(a,b)for a,b in I.combinations(S,2)}
def join(A,B):return {e(a,b)for a in A for b in B}
def es(x):return set(map(tuple,x))
def has_clique(n,E,k):
 Q=[set()for i in range(n)]
 for a,b in E:Q[a].add(b);Q[b].add(a)
 def rec(S,k):
  while len(S)>=k:
   x=min(S);S.remove(x)
   if k==1 or rec(S&Q[x],k-1):return True
  return False
 return rec(set(range(n)),k)
def word(n,F,w,k):
 assert len(w)==n and all(type(x)is int and 0<=x<k for x in w)
 assert all(w[a]!=w[b]for a,b in F)
def maps(a,allow_overlap=False):
 n=a['n'];out=[]
 for page,rot in zip(a['pages'],a['rot']):
  assert len(rot)==n and all(len(v)==len(set(v))and all(0<=p<n and p!=u and u in rot[p]for p in v)for u,v in enumerate(rot))
  darts={(u,v)for u,adj in enumerate(rot)for v in adj}
  P={e(*p)for p in darts};assert len(darts)==2*len(P) and P==es(page)
  seen=set();F=[]
  for d in sorted(darts):
   if d in seen:continue
   f=[];z=d
   while z not in seen:
    seen.add(z);u,v=z;f.append(u);z=v,rot[v][(rot[v].index(u)+1)%len(rot[v])]
   assert z==d;F.append(f)
  V=set(range(n))
  while V:
   s={min(V)};old=set()
   while s!=old:old=s;s=s|{b for a in s for b in rot[a]}
   m=sum(len(rot[v])for v in s)//2
   if m:assert len(s)-m+sum(f[0]in s for f in F)==2
   V-=s
  out.append((P,F))
 assert len(out)==2 and (allow_overlap or not out[0][0]&out[1][0])
 return out
def col(F,A,k):
 A=sorted(A);adj={u:{v for v in A if e(u,v)in F}for u in A};C={}
 def rec():
  if len(C)==len(A):return C.copy()
  v=max(set(A)-C.keys(),key=lambda u:(len({C[a]for a in adj[u] if a in C}),len(adj[u]),-u))
  seen={C[a]for a in adj[v]if a in C}
  for c in range(min(k,len(set(C.values()))+1)):
   if c in seen:continue
   C[v]=c;p=rec();del C[v]
   if p is not None:return p
 return rec()
def pat(n):
 def r(C):
  if len(C)==n:yield C;return
  for x in range(1+max(C)+1):yield from r(C+(x,))
 yield from r((0,))
def lift(E,M):return {e(M[a],M[b])for a,b in E}
# The packer prepends the independent stdlib rotation and coloring routines
# from verify_shared_native_palettes_6820.py.
def bparts(S):
 if not S:yield ();return
 for Q in bparts(S[1:]):
  yield ((S[0],),)+Q
  for j in range(len(Q)):yield Q[:j]+((S[0],)+Q[j],)+Q[j+1:]
def ec(n):return 0 if n<2 else 1 if n==2 else 3*n-6
def local(F,S,c,k):
 # Enforce a named boundary partition by identifying classes and
 # making the surviving distinct representatives a clique.
 W=sorted({v for f in F for v in f}|set(S))
 M=dict(zip(S,c));K0=len(set(c))
 for j,u in enumerate(x for x in W if x not in M):M[u]=K0+j
 X={(min(M[u],M[v]),max(M[u],M[v]))for u,v in F}
 if any(u==v for u,v in X):return None
 X|=pairs(range(K0));a=col(X,range(len(set(M.values()))),k)
 if a is None:return None
 return {u:a[M[u]]for u in W}
def hajos_rank9(E):
 U=set(range(27))
 for a in U:
  for b,c in sorted(E):
   if a in (b,c) or e(a,b) in E or e(a,c) in E:continue
   G=E-{(b,c)};W={b};old=set()
   while W!=old and len(W)<=13:
    old=W;W=W|{y for x in W for y in U-{a}if e(x,y) in G}
   if len(W)!=13 or c in W:continue
   L=W|{a};R=U-W
   P=(E & pairs(L))|{e(a,b)};Q=(E & pairs(R))|{e(a,c)}
   if len(P)!=65 or len(Q)!=65:continue
   assert E==((P|Q)-{e(a,b),e(a,c)})|{e(b,c)}
   if col(P,L,8) is None and col(Q,R,8) is None:
    # In any 8-colouring of the splice each deleted endpoint must
    # equal the identified root, contradicting the new cross edge.
    return a,b,c
 raise AssertionError('no verified Hajós rank-nine decomposition')

import ast
def cell(d):
 n=d['n'];P=maps(d);E=set.union(*(p for p,_ in P));H=set(d['authority']);u,v,x,y=[d[k]for k in ('u','v','x','y')]
 assert set(range(n))==H|{u,v,x,y} and len(H)==n-4
 B=E&pairs(H);assert col(B,H,6) is None and col(B,H,7)
 assert E==(B|join(H,[u,v])|{e(u,v),e(x,u)}|join([x],set(d['contacts'][0])-{u})|join([y],d['contacts'][1]))
 assert (set(d['contacts'][0])-{u})|set(d['contacts'][1])==H
 assert not (set(d['contacts'][0])-{u})&set(d['contacts'][1])
 word(n,E,d['word9'],9)
 # Boundary edge inequalities plus the rank-seven implication exhaust possibilities.
 A=[q for q in pat(4)if q[0]!=q[2] and q[2]!=q[3]and (q[0]!=q[1]or q[0]==q[3])]
 assert A==[(0,0,1,0),(0,1,1,0),(0,1,1,2),(0,1,2,0),(0,1,2,1),(0,1,2,3)]
 assert all(local(E,[x,y,u,v],q,9) is not None for q in A)
 print('single-flag rank-seven authority',n,len(E),tuple(map(len,d['pages'])),A)
 return E
def exclusive(d):
 n=d['n'];P=maps(d);E=set.union(*(p for p,_ in P));assert n==54 and len(E)==275
 a=d['host'];F=set.union(*(p for p,_ in maps(a)));x,y,b=a['ports'];e0=e(x,y)
 assert e0 in F and e(y,b) in F
 n0=31
 assert not any(x in p for p in es(a['pages'][1-a['active']]))
 H={p for p in F if max(p)<27};assert len(H)==129 and hajos_rank9(H) and not has_clique(27,H,8)
 K=d['terms'];T=d['fresh_outputs'];assert K[:4]==[27,28,29,30] and len(set(K))==5 and not pairs(K)&E
 assert {z for z in range(27) if any(e(z,t)in F-{e0} for t in K[:4])}==set(range(27))-{y,b}
 U=[{int(j):z for j,z in d[k].items()}for k in ('M0','M1')]
 assert U[0][d['cell0']['x']]==x and U[0][d['cell0']['y']]==y
 assert U[1][d['cell1']['x']]==K[-1] and U[1][d['cell1']['y']]==b
 assert U[0][d['cell0']['v']]==T[0] and U[1][d['cell1']['v']]==T[1]
 S=[cell(d[f])for f in ('cell0','cell1')]
 assert E==F-{e0}|{e(M[u],M[v])for M,p in zip(U,S)for u,v in p}|{e(*T)}
 assert all(any(set(r)<=set(f)for f in Q)for p,Q in P for r in d['rails'])
 Q=[(0,0,0,0,0,0,1,0,1),(0,0,0,0,0,0,1,0,2),(0,0,0,0,0,1,0,1,0),(0,0,0,0,0,1,0,2,0)]
 R=K+[y,b]+T
 D={ast.literal_eval(q):w for q,w in d['words'].items()}
 assert sorted(D)==Q
 for q,w in D.items():
  word(n,E,w,9)
  assert all((q[i]==q[j])==(w[R[i]]==w[R[j]])for i,j in I.combinations(range(9),2))
  assert sum(w[v]==w[K[0]]for v in T)==1
 # Any unanimous word hits one of y,b because of the independently
 # checked nine-rank donor; they are adjacent, so exactly one.
 # That corresponding cell fires, and the actual T0--T1 edge excludes
 # double output. The four literal words above cover the full palette table.
 print('native exclusive two-output',n,len(E),tuple(map(len,d['pages'])),T,'real compare',e(*T),'open rails',d['rails'])
def test(D):
 for i,d in enumerate(D['base']):
  exclusive(d)
  A=[p for p,_ in maps(d)];x,y=d['fresh_outputs'];u,v=[r[0]for r in d['rails']]
  W=D['seals'][i]
  assert {(q['page'],tuple(q['ends']),q['avoid'])for q in W}==set((g,(a,b),c)for g,(a,b,c)in I.product((0,1),[(x,v,y),(y,u,x)]))
  for z in W:
   Q=z['path'];a,b=z['ends'];c=z['avoid']
   assert Q[0]==a and Q[-1]==b and c not in Q and len(Q)==len(set(Q))
   assert e(a,b) not in A[z['page']]
   assert {e(u,v)for u,v in zip(Q,Q[1:])}<=A[z['page']]
 for b in D['boards']:
  i=b['base_index'];d=D['base'][i];F=set.union(*(p for p,_ in maps(d)));P=[p for p,_ in maps(b)];E=set.union(*P)
  n=b['n'];W=set(b['roots']);Q=set(b['outputs']);x,y=d['fresh_outputs'];u,v=[r[0]for r in d['rails']]
  assert Q==set(range(54,n));assert W==({x,y}if len(Q)==6 else {x,y,v})
  assert E==F|pairs(Q)|join(Q,W)
  assert W<=set(range(54)) and not W&Q
  R={e(*z)for z in d['rails']}
  assert b['both_open']
  maps(dict(n=n,pages=[sorted(p|R)for p in P],rot=b['both_rot']),allow_overlap=True)
  f=e(*b['fresh_ghost']['edge']);assert f in pairs(Q)
  maps(dict(n=n,pages=[sorted(p|R|{f})for p in P],rot=b['fresh_ghost']['rot']),allow_overlap=True)
  word(n,E,b['words']['word9'],9)
  M={int(j):z for j,z in d['M1'].items()}
  assert M[d['cell1']['u']]==v and M[d['cell1']['x']]in d['terms'] and e(v,M[d['cell1']['x']]) in F
  for w0 in d['words'].values():
   w=w0+sorted(set(range(9))-{w0[z]for z in W})[:len(Q)]
   word(n,E,w,9);c=w[d['terms'][0]]
   assert w[x]!=w[y] and c in (w[x],w[y])
   assert all(w[z]!=c for z in Q) and w[v]!=c and w[v]!=w[y]
   count=len({w[z]for z in Q}|({w[z]for z in W}-{c}))
   assert count==7 if len(Q)==6 or w[x]==c else count in (6,7)
  print('Native exclusive-hue readout',n,len(E),list(map(len,P)),'three physically simultaneous ghost-open edges.')
if __name__=='__main__':
 test(json.loads((__import__('pathlib').Path(__file__).parent/'certificate.json').read_text()))
