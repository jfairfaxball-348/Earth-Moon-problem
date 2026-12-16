import itertools,json,sys
from pathlib import Path
from collections import Counter
def E(x):return set(map(tuple,x))
def load(p):return json.loads(Path(p).read_text())
def part(k,w=()):
 if len(w)==k:yield w
 else:
  for c in range(max(w,default=-1)+2):yield from part(k,w+(c,))
def canon(w):
 d={};return tuple(d.setdefault(c,len(d))for c in w)
def colour(N,edges,pins,pat):
 G=[set()for _ in range(N)]
 for u,v in edges:G[u].add(v);G[v].add(u)
 w=[-1]*N;F=[0]*N
 for v,c in zip(pins,pat):
  if F[v]>>c&1:return None
  w[v]=c
  for u in G[v]:F[u]|=1<<c
 S=set(range(N))-set(pins)
 def rec(live):
  if not S:return True
  v=max(S,key=lambda v:(F[v].bit_count(),len(G[v]),-v))
  A=((1<<min(9,live+1))-1)&~F[v];S.remove(v)
  while A:
   bit=A&-A;A^=bit;c=bit.bit_length()-1;w[v]=c
   Z=[u for u in G[v] if not(F[u]&bit)]
   for u in Z:F[u]|=bit
   if rec(max(live,c+1)):return True
   for u in Z:F[u]^=bit
  S.add(v);w[v]=-1;return False
 return w if rec(max(pat,default=-1)+1) else None
def combine(V,T,J):
 C=list(V)+[-1]*(51-len(V));assert len(C)==51
 for unit,m in zip(T,J):
  fixed={unit[v]:C[m[v]] for v in (17,18,12,1)}
  q=dict(fixed);spent=set(fixed.values())
  for v,x in enumerate(unit):
   if x not in q:
    t=min(set(range(9))-spent);q[x]=t;spent.add(t)
   y=m[v];assert C[y] in (-1,q[x]);C[y]=q[x]
 return C

def geometry(d):
 n=d['n'];edges=E(d['edges']);P=list(map(E,d['pages']))
 assert not P[0]&P[1] and P[0]|P[1]==edges
 for p,R in zip(P,d['rot'],strict=True):
  assert len(R)==n
  D={(a,b)for u,v in p for a,b in ((u,v),(v,u))}
  assert {(u,v)for u,L in enumerate(R)for v in L}==D
  assert all(len(L)==len(set(L))for L in R)
  V=set(range(n))
  while V:
   comp=[min(V)];V.remove(comp[0])
   for u in comp:
    for v in R[u]:
     if v in V:comp.append(v);V.remove(v)
   if len(comp)==1:continue
   Q={(a,b)for a in comp for b in R[a]};m=len(Q)//2;faces=0
   while Q:
    a,b=z=min(Q);faces+=1
    while (a,b)in Q:
     Q.remove((a,b));a,b=b,R[b][(R[b].index(a)+1)%len(R[b])]
    assert (a,b)==z
   assert len(comp)-m+faces==2
 N=[set()for _ in range(n)]
 for a,b in edges:N[a].add(b);N[b].add(a)
 def clique(V,k):
  while len(V)>=k:
   a=min(V);V.remove(a)
   if k==1 or clique(V&N[a],k-1):return True
  return False
 assert not clique(set(range(n)),8)
 proper(d['word9'],n,edges)
 return P

def proper(w,n,E):
 assert len(w)==n and all(isinstance(c,int) and 0<=c<9 for c in w)
 assert all(w[a]!=w[b]for a,b in E)

def replay(source,target):
 h=load(source/'two-demand-positive-transfer.json');t=load(source/'positive-transfer-module.json');f=load(source/'forked-positive-feedback.json')
 d=load(target/'hub-21-101.json');b=load(target/'fork-51-278.json')
 c=load(target/'fork-51-280.json')
 H0=E(h['edges']);F0=E(f['edges']);H=E(d['edges']);F=E(b['edges']);C=E(d['missing'])
 assert C==E(h['missing']) and not H&C
 P=geometry(d);Q=geometry(b)
 x=(1,17);y=(16,18)
 assert H==H0|{x,y} and H0.isdisjoint({x,y})
 assert F==F0|{x} and x not in F0 and y not in F
 assert P==[E(h['pages'][0])|{x},E(h['pages'][1])|{y}]
 assert Q==[E(f['pages'][0])|{x},E(f['pages'][1])]
 assert len(H)==101 and list(map(len,P))==[51,50]
 assert len(F)==278 and list(map(len,Q))==[139,139]
 VETO={(1,20),(12,18)};Q2=geometry(c)
 assert len(E(c['edges']))==280 and list(map(len,Q2))==[141,139]
 assert Q2==[Q[0]|VETO,Q[1]] and E(c['edges'])==F|VETO
 assert c['pins']==b['pins'] and all(set(e)<=set(c['pins']) for e in VETO)
 assert set(d['minima'])=={''.join(map(str,p))for p in part(4)}
 old=load(source/'two-demand-minima.json')
 for z,r in d['minima'].items():
  w=r['word9'];k=r['minimum'];p=tuple(map(int,z))
  proper(w,21,H);assert tuple(w[17:21])==p
  assert sum(w[u]==w[v]for u,v in C)==k
  if k:
   for X in itertools.combinations(sorted(C),k-1):
    assert not colour(21,H|(C-set(X)),list(range(17,21)),p)
 assert {z:(old[z]['count'],r['minimum'])for z,r in d['minima'].items()if r['minimum']!=old[z]['count']}=={'0111':(1,2),'0121':(0,1),'0122':(1,2)}
 M=[dict(m)for m in f['maps']];tp=[17,18,12,1]
 assert F0==H0|{tuple(sorted((m[a],m[b])))for a,b in E(t['edges'])for m in M}
 assert all(set(m)==set(range(19))and len(set(m.values()))==19 for m in M)
 assert all(set(M[i].values())&(set(range(21))|set(M[1-i].values()))=={M[i][v]for v in tp}for i in range(2))
 V=b['pins'];assert V==[17,18,19,20,1,12,15]
 patterns={p:w for p in part(4)if (w:=colour(19,E(t['edges']),tp,p)) is not None}
 live=Counter();lost=Counter();checked=set();fenced=Counter()
 for p in part(7):
  g=dict(zip(V,p));U=[canon(tuple(g[m[v]]for v in tp))for m in M]
  if not all(q in patterns for q in U):continue
  before=colour(21,H0,V,p);after=colour(21,H0|{x},V,p)
  if before is None:assert after is None;continue
  mode=''.join(str(int(a))for a in (g[17]==g[18],g[19]==g[20],g[1]==g[12],g[1]==g[15]))
  k=''.join(map(str,p))
  if after is None:
   w=b['excluded_old_words'][k];proper(w,51,F0);assert tuple(w[v]for v in V)==p
   assert w[1]==w[17];assert colour(21,H0|{y},V,p) is not None
   checked.add(k);lost[mode]+=1
  else:
   w=combine(after,[patterns[q]for q in U],M);proper(w,51,F);live[mode]+=1
   if all(g[u]!=g[v]for u,v in VETO):
    proper(w,51,E(c['edges']));fenced[mode]+=1
 assert checked==set(b['excluded_old_words']) and live==b['surviving'] and lost==b['lost']
 assert sum(live.values())==166 and lost=={'0000':35,'0100':7}
 assert fenced==c['surviving'] and sum(fenced.values())==116 and fenced['0000']==30
 print('51/280: double comparison removes another 50 whole port modes.')
 print('21/101: three sharper cut minima. 51/278: 42 fewer seven-port modes; 166 survive.')

if __name__=='__main__':
 import argparse
 p=argparse.ArgumentParser()
 p.add_argument('source',type=Path,help='Agent B positive-cut-cap packet, pinned in README')
 a=p.parse_args();replay(a.source,Path(__file__).resolve().parent)
