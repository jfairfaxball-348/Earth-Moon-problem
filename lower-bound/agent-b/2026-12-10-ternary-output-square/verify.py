# Agent A source-board verification routines from commit e86e77206a6bf1ae8d909820302ee0927d6e72cb.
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
import ast
def rank21(E,seed):
 U=set(range(21));a=seed['root'];b,c=seed['outlets'];L=set(range(11));R=set(range(11,21))|{a}
 F=E&pairs(L);G=E&pairs(R)
 assert len(E)==99 and len(F)==len(G)==49 and E==F|G|{e(b,c)}
 assert e(a,b)not in E and e(a,c)not in E
 for S,A in [(L,F|{e(a,b)}),(R,G|{e(a,c)})]:
  K={u for u in S if all(u==v or e(u,v)in A for v in S)}
  assert len(K)==6
  B=S-K;H=A&pairs(B);assert len(B)==5 and len(H)==5 and all(sum(u in f for f in H)==2 for u in B)
  # The only simple 2-regular five-vertex graph is the 5-cycle.
  assert A==pairs(K)|join(K,B)|H
 assert not has_clique(21,E,8)
def small_common(d):
 n=d['n'];W=maps(d);F=set.union(*(p for p,_ in W));s=d['source'];E=set.union(*(p for p,_ in maps(s)));a,b=d['old'];u,v=d['fresh'];x=s['term'];T=s['terms'];assert a!=b and e(a,b)in E and x in T
 old=s.get('donor',s.get('base',{}).get('donor'));assert old is not None
 H={p for p in E if max(p)<21};rank21(H,old)
 assert d['terms']==T and not (pairs(T)&F)
 assert E==H|{e(i,t)for i in range(21)for t in T if e(i,t)in E}
 assert set(range(21))-{i for i in range(21)if any(e(i,t)in E for t in T)}=={a,b}
 assert not any(x in p for p in es(s['pages'][s['quiet']]))
 V={a};P0=es(s['pages'][s['quiet']])
 while True:
  P1=V|{l for k in P0 for l,r in (k,k[::-1])if r in V}
  if V==P1:break
  V=P1
 assert b not in V
 M0={int(i):j for i,j in d['M0'].items()};M1={int(i):j for i,j in d['M1'].items()}
 assert (set(M0.values())&set(M1.values()))=={x}
 C0=d['cell0'];C1=d['cell1']
 assert M0[C0['x']]==M1[C1['x']]==x and M0[C0['y']]==a and M1[C1['y']]==b
 assert M0[C0['v']]==u and M1[C1['v']]==v
 B0=cell(C0);B1=cell(C1)
 assert F==E|{e(M[i],M[j])for M,B in [(M0,B0),(M1,B1)]for i,j in B}|({e(u,v)}if d['compare'] else set())
 assert all(any(set(z)<=set(f)for f in Q)for p,Q in W for z in d['rails'])
 D0={ast.literal_eval(k):w for k,w in d['words'].items()};Z=T+[a,b,u,v]
 for p,w in D0.items():
  word(n,F,w,9)
  assert all((p[i]==p[j])==(w[Z[i]]==w[Z[j]])for i,j in I.combinations(range(len(Z)),2))
  assert w[u]==w[x] or w[v]==w[x]
  if d['compare']:assert sum(w[j]==w[x]for j in (u,v))==1
 if d['compare']:
  full={tuple([0]*len(T)+list(p))for p in [(0,1,0,1),(0,1,0,2),(1,0,1,0),(1,0,2,0)]}
  assert set(D0)==full
 print('native small exclusive',n,len(F),tuple(map(len,d['pages'])),len(T),d['old'],d['fresh'],d['rails'])
 return F
def small_nae(d):
 s=d['base'];E=small_common(s);n=d['n'];W=maps(d);F=set.union(*(p for p,_ in W));A={e(*r)for r,h in d['add']}
 assert len(A)==2 and F==E|A and not E&A
 T=s['terms'];assert len(T)==3
 for j,v in enumerate(s['fresh']):assert len(A&{e(v,u)for u in [s['old'][j],*T]})==1
 Q={ast.literal_eval(c):w for c,w in d['words'].items()}
 assert set(Q)==set(pat(3))-{(0,0,0)}
 for c,w in Q.items():
  word(n,F,w,9)
  assert all((c[i]==c[j])==(w[T[i]]==w[T[j]])for i,j in I.combinations(range(3),2))
 # Unanimity is impossible because the two added comparisons each
 # kill one of the exhaustive returns at a different fresh site.
 R={e(*r)for r in s['rails']}
 if d.get('ghost'):
  for p,rr in zip(d['pages'],d['ghost']):
   maps(dict(n=n,pages=[sorted(es(p)|R),[]],rot=[rr,[[]for i in range(n)]]))
 print('native exact ternary NAE',n,len(F),tuple(map(len,d['pages'])),T,'both rails',bool(d.get('ghost')))

def check(d,E,R,expected=True):
 n=d['n'];B={(i,j)for i,j in I.combinations(range(len(R)),2)if e(R[i],R[j])in E}
 K={tuple(map(int,k))for k in d['modes']}
 M={q for q in pat(len(R))if len(set(q[:3]))>1 and all(q[i]!=q[j]for i,j in B)}
 if expected:assert K==M
 else:assert K<=M
 for k,w0 in d['modes'].items():
  w=list(map(int,w0));word(n,E,w,9);q=list(map(int,k))
  assert all((q[i]==q[j])==(w[R[i]]==w[R[j]])for i,j in I.combinations(range(len(R)),2))
 return K

def both(d,R):
 n=d['n'];P=[es(p)|R for p in d['pages']]
 maps(dict(n=n,pages=[sorted(p)for p in P],rot=d['open_rot']),allow_overlap=True)

def main():
 import base64,zlib,hashlib
 file=json.loads((__import__('pathlib').Path(__file__).parent/'certificate.json').read_text())
 raw=zlib.decompress(base64.b85decode(file['payload']))
 assert hashlib.sha256(raw).hexdigest()==file['sha256']
 D=json.loads(raw)
 for d in D['base']:small_nae(d)
 for d in D['profiles']:
  A=D['base'][d['base_index']];R=A['base']['terms']+sum(A['base']['rails'],[])
  assert d['boundary']==R and len(set(R))==7
  F=set.union(*(P for P,_ in maps(A)))
  E=set.union(*(P for P,_ in maps(d)))
  assert E==F|({e(*d['extra'])}if d['extra']else set())
  both(d,{e(*x)for x in A['base']['rails']});check(d,E,R)
  print('exact seven-site modes',len(E),len(d['modes']))
 for d in D['crowns']:
  b=D['profiles'][d['base_case']];A=D['base'][b['base_index']]
  F=set.union(*(P for P,_ in maps(b)));E=set.union(*(P for P,_ in maps(d)))
  R=b['boundary'];ports=set(R[3:]);t=R[0]
  assert len(ports)==4
  Q=set(d['new_crown']);n0=b['n']
  if d['kind']=='common':
   assert Q==set(range(n0,d['n'])) and d['hosts'] in (sorted(ports),sorted(ports|{t}))
   assert E==F|pairs(Q)|join(Q,d['hosts'])
  else:
   x=d['extra_site'];assert Q=={t,n0,n0+1,n0+2} and x==d['n']-1
   assert E==F|pairs(Q)|join(Q-{t},ports)|join({x},Q|set(d['sees'])) and len(d['sees'])==2
  assert set(d['modes'])==set(b['modes'])
  for key,w0 in d['modes'].items():
   w=list(map(int,b['modes'][key]+w0));word(d['n'],E,w,9)
  both(d,{e(*x)for x in A['base']['rails']})
  print('native boundary crown',d['n'],len(E),len(d['modes']),'with simultaneous rails')

if __name__=='__main__':main()
