# Source-board structure and rank replay from Agent A, commit d185682635eed83c42ce64d22dd4f81eedc73072.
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
def maps(a):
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
 assert len(out)==2 and not out[0][0]&out[1][0]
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
def stronger(d):
 base=d['base'];exclusive(base)
 n=d['n'];E=set.union(*(p for p,_ in maps(d)));F=set.union(*(p for p,_ in maps(base)))
 mu=d['mode'];T=base['terms'];R=base['fresh_outputs'];z=base['old_outlets'];A={e(*f)for f,h in d['new_comparisons']};assert F|A==E and not F&A
 assert len(A)==(2 if mu==2 else 1)
 legal=[{e(R[j],x)for x in [z[j],T[3],T[4]]}for j in (0,1)]
 if mu==2:assert all(A&a for a in legal)
 else:assert A<=legal[mu]
 table={ast.literal_eval(t):w for t,w in d['witnesses'].items()}
 if mu==2:assert set(table)==set(pat(5))-{(0,)*5}
 for t,w in table.items():
  word(n,E,w,9);V=T if mu==2 else T+z+R
  assert all((t[i]==t[j])==(w[a]==w[b])for (i,a),(j,b)in I.combinations(enumerate(V),2))
  if mu<2:assert w[R[mu^1]]==w[T[0]] and w[R[mu]]!=w[T[0]]
 assert [all(any(set(r)<=set(f)for f in Q)for p,Q in maps(d))for r in base['rails']]==d['opens']
 print('native controlled variant',n,len(E),tuple(map(len,d['pages'])),'mode',mu,'word count',len(table),'open rails',d['opens'])
def common(d):
 n=d['n'];W=maps(d);F=set.union(*(p for p,_ in W));s=d['source'];E=set.union(*(p for p,_ in maps(s)));a,b=d['old'];u,v=d['fresh'];x=s['term'];T=s['terms'];assert a!=b and e(a,b)in E and x in T
 assert d['terms']==T and not (pairs(T)&F)
 H={p for p in E if max(p)<27};assert hajos_rank9(H) and not has_clique(27,H,8)
 assert E==H|{e(i,t)for i in range(27)for t in T if e(i,t)in E}
 assert set(range(27))-{i for i in range(27)if any(e(i,t)in E for t in T)}=={a,b}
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
 print('native common-probe two-return',n,len(F),tuple(map(len,d['pages'])),'spokes to donor',sum(e(x,u)in E for u in range(27)),d['old'],d['fresh'],d['rails'],len(D0))

def check_mount(A,d,kind):
    n=d['n'];P=[p for p,_ in maps(d)];E=set.union(*P);F=set.union(*(p for p,_ in maps(A)))
    B=d['local'] if kind=='cycle' else d['B'];Q=set.union(*(p for p,_ in maps(B)))
    R={int(s):x for s,x in d['map'].items()}
    assert len(R)==len(set(R.values()))==B['n']
    assert set(R.values())&set(range(54))=={19,49}
    assert n==54+B['n']-2 and E== F|{e(R[x],R[y])for x,y in Q}|es(d.get('extra',[]))
    C=set(B['core']);U=set(B['rim']);H={f for f in Q if set(f)<=U}
    assert len(C)==6 and len(U)==5 and len(H)==5 and all(sum(x in f for f in H)==2 for x in U)
    assert pairs(C)|join(C,U)|H<=Q
    assert {R[x]for x in B['root']}=={19,49} and e(*B['root']) in H
    J=es(d['open'])
    for P0,P1 in zip(P,d['ghost']):maps(dict(n=n,pages=[sorted(P0|J),[]],rot=[P1,[[]for i in range(n)]]))
    assert {e(19,49),e(37,38)}<=J
    modes=set()
    for key,w in d['modes'].items():
        word(n,E,w,9)
        assert w[19]==w[27]==w[28]==w[29]==w[30] and w[53]!=w[19] and w[19]!=w[49]
        c,d0=w[19],w[49];Z=set(range(9))-{w[R[z]]for z in C};assert len(Z)==3 and {c,d0}<=Z
        t,=Z-{c,d0};assert any(w[R[z]]==t for z in U-set(B['root']))
        if kind=='cycle':
            M={c:0,d0:1,t:2}
            modes.add(tuple(M[w[x]]for x in d['fresh']))
        else:
            a,=B['names'];x,=B['readers']
            assert Q==pairs(C)|join(C,U)|H|{e(x,v)for v in (C-{a})|set(B['root'])}
            assert w[R[x]] in {t,w[R[a]]}
            modes.add('spare' if w[R[x]]==t else 'named')
    if kind=='cycle':
        K={x:i for i,x in enumerate(d['fresh'])}
        allowed=set()
        for q in I.product(range(3),repeat=3):
            W=dict(zip(d['fresh'],q))|{19:0,49:1}
            if all(W[R[a]]!=W[R[b]]for a,b in H):allowed.add(q)
        assert modes==allowed and len(modes)==5
    else:assert modes=={'spare','named'}
    print('native deterministic readout',kind,n,len(E),list(map(len,P)),len(modes),'exact branches; simultaneous',sorted(J))

def sealed_source(A):
    stronger(A);d=A['base'];p,q=d['old_outlets'];a,b=d['fresh_outputs'];tt=d['terms']
    assert [p,q]==[15,19] and [a,b]==[38,49] and tt==[27,28,29,30,53]
    E=set.union(*(p for p,_ in maps(A)))
    assert {e(p,a),e(q,b),e(p,q)}<=E
    # If 30 equals old 15, its actual cell returns at 38, contrary to
    # edge 15--38. The original 25/27 cover then forces old 19 under
    # four-site agreement. The second cell likewise rules out 53=19.
    assert int(d['M0'][str(d['cell0']['x'])])==30 and int(d['M1'][str(d['cell1']['x'])])==53

if __name__=='__main__':
    from pathlib import Path
    D=json.loads((Path(__file__).parent/'certificate.json').read_text())
    A=D['A'];sealed_source(A);check_mount(A,D['cycle'],'cycle')
    for d in D['docks']:check_mount(A,d,'dock')
