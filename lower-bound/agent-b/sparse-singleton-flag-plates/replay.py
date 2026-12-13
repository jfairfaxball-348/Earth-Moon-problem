"""Native 17-body Hall-gate matching cut (stdlib replay)."""
import itertools as I, json, gzip, base64, sys
def edge(a,b):return (a,b) if a<b else (b,a)
def pairs(A):return set(I.combinations(sorted(A),2))
def proper(E,w,n,k):
 assert len(w)==n and set(w)==set(range(k))
 assert all(w[a]!=w[b] for a,b in E)
def geom(d):
 n=d['n'];E=set(map(tuple,d['edges']));P=[set(map(tuple,p))for p in d['pages']]
 assert len(P)==2 and P[0]|P[1]==E and not P[0]&P[1]
 assert len(E)==len(d['edges']) and all(0<=a<b<n for a,b in E)
 for T,R in zip(P,d['rot']):
  assert len(R)==n and all(len(x)==len(set(x))for x in R)
  D={(u,v)for u,U in enumerate(R) for v in U};assert D=={p for a,b in T for p in ((a,b),(b,a))}
  S=set(range(n))
  while S:
   a=min(S);S.remove(a);V=[a]
   for u in V:
    for v in R[u]:
     if v in S:S.remove(v);V.append(v)
   P0={(u,v)for u,v in D if u in V};m=len(P0)//2;f=0
   if not P0:continue
   while P0:
    s=x=min(P0);f+=1
    while x in P0:
     P0.remove(x);u,v=x;x=(v,R[v][(R[v].index(u)-1)%len(R[v])])
    assert x==s
   assert len(V)-m+f==2
 return E,P
def masks(n,E):
 B=[0]*n
 for a,b in E:B[a]|=1<<b;B[b]|=1<<a
 return B
def find(n,E,k,fixed=()):
 A=masks(n,E);L=[(1<<k)-1]*n;W=[-1]*n;U=(1<<n)-1;S=0
 for u,c in fixed:
  assert L[u]>>c&1
  W[u]=c;S|=1<<c;U^=1<<u
  x=A[u]&U
  while x:
   g=x&-x;x^=g;L[g.bit_length()-1]&=~(1<<c)
 def go(U,S):
  if not U:return W.copy()
  B=[u for u in range(n) if U>>u&1]
  u=min(B,key=lambda a:(L[a].bit_count(),-(U&A[a]).bit_count(),a))
  extra=((1<<k)-1)^S;C=L[u]&(S|(extra&-extra));U^=1<<u
  for c in range(k):
   t=1<<c
   if not C&t:continue
   X=[];V=A[u]&U
   while V:
    x=V&-V;V^=x;v=x.bit_length()-1
    if L[v]&t:L[v]^=t;X.append(v)
   W[u]=c;z=go(U,S|t)
   if z is not None:return z
   for v in X:L[v]^=t
  W[u]=-1
  return None
 return go(U,S)
def patterns(k):
 if k==0:yield ()
 else:
  for W in patterns(k-1):
   for i in range(2+max(W,default=-1)):yield W+(i,)
def join_rank8(D,E):
 C=[u for u in D if sum(u in e for e in E if set(e)<=D)==9]
 S=D-set(C);assert len(C)==len(S)==5 and pairs(D)-pairs(S)<=E
 M=masks(max(D)+1,{p for p in E if p[0] in S and p[1] in S})
 assert all(M[u].bit_count()==2 for u in S)
 # Every simple 2-regular graph of order five is C5.
 return C,S



from pathlib import Path
d=json.loads(Path(__file__).with_name('graph.json').read_text());T=d['flags']
X={u for u,v in T};D=set(d['oldbody']);v=d['apex']
for key,m in [('stripped',56),('single_complement',63)]:
 t=d[key];E,P=geom(t);n=t['n'];assert n==14 and len(E)==m and X|D|{v}==set(range(n))
 C,R=map(set,join_rank8(D,E))
 assert all(edge(a,v)in E for a in D) and not E&pairs(X)
 for u,w in T:
  assert w in R and edge(u,w)not in E
  assert all(edge(u,a)in E or edge(w,a)in E for a in R-{w})
 if key=='single_complement': assert {a for a in D|{v}if edge(a,13)not in E}=={1,5}
 cert={}
 for r in patterns(5):
  if max(r)!=2:continue
  W=dict(zip(sorted(R),[6+j for j in r]));W.update(zip(sorted(C),range(5)));W[v]=5
  if any(W[a]==W[b]for a,b in E if a in W and b in W):continue
  S=sorted(X);A=[sorted(set(range(9))-{W[a]for a in W if edge(a,b)in E})for b in S]
  for j in I.product(*A):
   z=W|dict(zip(S,j));w=[z[u]for u in range(n)];proper(E,w,n,9)
   F=''.join(str(int(w[u]==w[a]))for u,a in T);cert.setdefault(F,w)
   if key=='single_complement':assert (w[13]==w[5])==(F[2]=='0')
 assert set(cert)=={'000','001','010','100'}
 print(key,n,m,'actual layers',list(map(len,P)),'exact flags',sorted(cert))
 for f in sorted(cert):print(f,cert[f])

F=d['closed_compact_overlay'];E=set(map(tuple,F['edges']));n=F['n']
assert n==52 and len(E)==289
Fcap=set(map(tuple,d['stripped']['edges']))
Fsel={e for e in map(tuple,d['single_complement']['edges']) if set(e)<=D|{v,13}}
assert len(Fsel)==59
assert {a for a in D|{v}if edge(a,13)not in Fsel}=={1,5} and edge(1,5)in Fsel
E0=set()
A,B=[{int(k):u for k,u in j.items()}for j in F['cap_maps']]
for J in (A,B):
 assert len(set(J.values()))==14
 E0.update(edge(J[a],J[b])for a,b in Fcap)
for (p,a),m in zip(T,F['selector_maps']):
 J={int(k):u for k,u in m.items()}
 assert len(set(J.values()))==12 and A[p]==B[p]==J[13] and J[1]==A[a] and J[5]==B[a]
 E0.update(edge(J[a],J[b])for a,b in Fsel)
assert E0==E
# Each selector chooses exactly one flag, but two caps cannot accept
# three true flags in total. This proves no9 on the exact union.
proper(E,F['word10'],n,10)
r=F['linker'];Y=set(r['clique']);a=r['pivot']
assert len(Y)==8 and a not in Y and pairs(Y)<=E
assert {int(x)for x in r['support']}=={c for c in Y if edge(a,c)not in E}
for c,Z in r['support'].items():
 Z=set(Z);c=int(c)
 assert len(Z)==8 and not Z&(Y|{a}) and pairs(Z)<=E
 assert all(edge(a,z)in E or edge(c,z)in E for z in Z)
print('52/289 compact overlay is exact ten and closed by explicit literal K8 linker; do not placement-search these same labels')
