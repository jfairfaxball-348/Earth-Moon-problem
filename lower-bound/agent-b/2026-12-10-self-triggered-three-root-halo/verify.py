# The source-board verification routines through check_self_trigger are
# from Agent A, commit de73b732df76566bbeed2d874b1a3482e4caa11f.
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
def check_self_trigger(d):
 n=d['n'];P=maps(d);E=set.union(*(p for p,_ in P));cp=d['cell'];F=cell(cp)
 t,a=d['input'];b,v=d['returnports'];terms=d['terms']
 assert sorted(terms)==list(range(27,31))
 M={int(u):z for u,z in d['M'].items()}
 assert M[cp['x']]==t and M[cp['y']]==a and M[cp['v']]==v
 assert M[cp['u']]==d['rail'][0] and v==d['rail'][1]
 B=set.union(*(p for p,_ in maps(d['base'])))-{e(t,a),e(t,b)}
 assert E==B|{e(M[u],M[v])for u,v in F}
 assert {p for p in E if max(p)<27}=={p for p in B if max(p)<27}
 assert hajos_rank9({p for p in B if max(p)<27})
 assert set(range(27))-{v for v in range(27)if any(e(v,t)in B for t in terms)}=={a,b}
 assert all(not (t in g)for g in es(d['base']['pages'][1-d['shared_phase_page']])-{e(t,a),e(t,b)})
 assert all(any(set(d['rail'])<=set(f)for f in Q)for _,Q in P)
 for z,w in d['words'].items():
  q=ast.literal_eval(z);R=terms+[a,b,v]
  word(n,E,w,9)
  assert all((q[i]==q[j])==(w[R[i]]==w[R[j]])for i,j in I.combinations(range(len(R)),2))
  assert w[terms[0]] in {w[b],w[v]}
 # If all four terminals agree, the donor sees that hue at a or b.
 # In the a branch flag t=a is automatic, so rank-seven cell returns it at v.
 print('native self-triggered sparse return',n,len(E),tuple(map(len,d['pages'])),d['returnports'],'certified rows',len(d['words']),'open output',d['rail'])

def subdivision(Q):
 # Suppress the degree-two subdivision vertices; certify a simple K3,3.
 L={v:{w for f in Q if v in f for w in f if w!=v}for v in {x for p in Q for x in p}}
 R={v for v in L if len(L[v])!=2}
 assert len(R)==6 and all(len(L[v])==3 for v in R)
 J=set();N=set(Q)
 for v in R:
  for x in L[v]:
   f=e(v,x)
   if f not in N:continue
   N.remove(f);a,b=v,x
   while b not in R:
    z=next(u for u in L[b]if u!=a)
    N.remove(e(b,z));a,b=b,z
   assert b!=v and e(v,b) not in J
   J.add(e(v,b))
 assert not N and len(J)==9
 a=min(R);Y={v for v in R if e(a,v)in J}
 assert len(Y)==3 and J=={e(x,y)for x,y in I.product(Y,R-Y)}

def test_halo(d):
 s=d['source'];check_self_trigger(s)
 A=[P for P,_ in maps(s)];P=[P for P,_ in maps(d)]
 n=d['n'];U=set(d['readers']);b,u,v=d['wells']
 assert [b,v]==s['returnports'] and [u,v]==s['rail']
 assert U==set(range(s['n'],n)) and len(U)==5
 g=d['phase'];R=e(u,v);W=pairs(U)
 B={e(x,y)for x,y in zip(sorted(U),sorted(U)[1:])}
 assert P[g]==A[g]|B|join(U,{u,v})
 assert P[1-g]==A[1-g]|(W-B)|join(U,{b})
 E=P[0]|P[1]
 assert len(E)==sum(map(len,A))+25
 for q in d['open_charts']:
  f=e(*q['extra']);assert f in W
  G=[p|{f,R}for p in P]
  maps(dict(n=n,pages=[sorted(p)for p in G],rot=q['rot']),allow_overlap=True)
 assert {e(*x['extra'])for x in d['open_charts']}==es(d['open']) and len(d['open_charts'])==2
 for q in d['seals']:
  f=e(*q['added']);Q={e(*x)for x in q['subdivision']}
  assert b in f and f[0]!=f[1] and ({u,v}&set(f))
  assert f in Q and not f in A[q['sheet']] and Q<=A[q['sheet']]|{f}
  subdivision(Q)
 assert {(q['sheet'],e(*q['added'])) for q in d['seals']}==set(I.product((0,1),{e(b,u),e(b,v)}))
 for k,w0 in s['words'].items():
  w=list(w0)+sorted(set(range(9))-{w0[b],w0[u],w0[v]})[:5]
  word(n,E,w,9);T=set(s['terms']);c=w[min(T)]
  assert len({w[x]for x in T})==1 and c in (w[b],w[v]) and w[u]!=c
  assert all(w[x] not in {w[b],w[u],w[v]}for x in U)
  assert d['word_patterns'][k]==[len({w[b],w[u],w[v]}),len({w[x]for x in U}|({w[b],w[v],w[u]}-{c}))]
 print('native five-site triple-root reader',n,len(E),list(map(len,P)),'two output rails; fixed-source six-site halo excluded by seals.')
if __name__=='__main__':
 for d in json.loads((__import__('pathlib').Path(__file__).parent/'certificate.json').read_text()):test_halo(d)
