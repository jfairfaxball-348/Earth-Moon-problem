"""Replay reverse demands and a genuinely overlapped two-polarity assembly."""
from pathlib import Path
from itertools import combinations
from base64 import b85decode
from gzip import decompress
import json,sys
P=Path(__file__).resolve().parent
Q=P.parent/'guarded-private-fallback'
if not Q.exists():Q=P.parent/'guarded_private_fallback_checkpoint'
sys.path.insert(0,str(Q))
import replay as inherited
from rotation import edge,edges
from controls import geom,word
def load(k):return json.loads(decompress(b85decode(''.join((P/k).read_text().split()))))
def K(U):return set(combinations(sorted(U),2))
def inverse_local(d,E):
 n=d['n'];F=geom(d);word(d,F,9);assert (n,d['apex'],d['quiet'])==(38,37,[30,31])
 h=d['hinge'];H=[edges(q,29)for q in d['legacy_pages']];assert set.union(*H)==E and not H[0]&H[1]
 T=d['tile'];Q=[edges(x,T['n'])for x in T['pages']]
 assert T['n']==10 and not Q[0]&Q[1] and (Q[0]|Q[1])&K(range(9))==K(range(9))-{(0,1)}
 assert T['quiet']==[2,3] and all(not set(e)&{2,3}for e in Q[0])
 M=dict(d['tile_map']);assert set(M)==set(range(10)) and len(set(M.values()))==10
 assert [M[x]for x in (0,1,2,3,9)]==[h,29,30,31,37] and set(M.values())&set(range(29))=={h}
 V=[]
 for i,q in enumerate(H):
  def f(u):return 29 if i and u==h else u
  V.append({edge(f(a),f(b))for a,b in q}|{edge(M[a],M[b])for a,b in Q[i]})
 assert V==[edges(p,n)for p in d['pages']]
 assert set(d['old'])==set(range(37)) and (31,37)in F
 # Eight colours force both cut ends to agree, recovering E at eight.
 return set(d['old'])
def inverter(d,E):
 n=d['n'];G=geom(d);assert n==290 and len(G)==1397
 L=[inverse_local(a,E)for a in d['locals']]
 V=[{(0,1)},set()];U=[];ports=[]
 for i,(row,h,j) in enumerate(d['maps']):
  M=dict(row);s=d['locals'][j];assert set(M)==set(range(s['n']))and len(set(M.values()))==len(M)
  assert M[37]==i//4
  U.append({M[u]for u in L[j]});ports.append((M[30],M[31]))
  for z,p in enumerate(s['pages']):V[z^h]|={edge(M[a],M[b])for a,b in p}
 assert [list(a)for a in ports]==d['ports'] and len(ports)==8
 assert all(ports[i]==ports[i+4][::-1]for i in range(4))
 assert all(a&b==(set(ports[i])if j==i+4 else set())for (i,a),(j,b)in combinations(list(enumerate(U)),2))
 V[1]-=V[0];assert V==[edges(q,n)for q in d['pages']]
 S=set(sum([list(t)for t in ports],[]))
 for i,(_,v) in enumerate(ports):assert edge(i//4,v)in G
 for name in ('different','equal'):
  w=d['mode_words'][name];same=name=='equal';F=G-{(0,1)}if same else G
  word({'n':n,'word9':w},F,9);assert w[0]==0 and w[1]==int(not same)
  count=sum(any(w[u]==w[i//4]for u in A-S)for i,A in enumerate(U));assert count==(8 if same else 0)
 print('Inverse outlet polarity',n,len(G),'fallback eight if equal, zero if different')
 return G,U,S
def main():
 E=inherited.prior.donor();F=inherited.load('backup.b85');inherited.arm_word_checks(F,E,'backup')
 d=load('polarity.b85');G,U,S=inverter(d['inverse'],E)
 n1=F['n'];n2=d['inverse']['n'];M={v:v if v<2 else n1+v-2 for v in range(n2)};n=n1+n2-2
 B=[edges(q,n1)|{edge(M[a],M[b])for a,b in w}for q,w in zip(F['pages'],d['inverse']['pages'])]
 J=d['identified'];a,b=J;assert 2<=a<n1<=b<n
 X=[u if u<b else (a if u==b else u-1)for u in range(n)]
 assert d['n']==n-1 and d['map']==X
 Y=[{edge(X[u],X[v])for u,v in Q}for Q in B];Y[1]-=Y[0]
 H=geom(d);assert Y==[edges(q,n-1)for q in d['pages']] and len(H)==2930
 assert len({X[i]for i in range(n1)})==n1 and len({X[i]for i in M.values()})==n2
 V=[];J1={X[u]for u in F['ports']};J2={X[M[u]]for u in S}
 for row,z,j in F['maps']:
  A0=dict(row);V.append({X[A0[u]]for u in F['locals'][j]['old']})
 U=[{X[M[u]]for u in N}for N in U]
 assert set(d['sharp_words'])=={'equal','first','second'}
 for name in d['sharp_words']:
  w=d['sharp_words'][name];same=name=='equal'
  word({'n':n-1,'word9':w},H-{(0,1)}if same else H,9)
  assert w[0]==0 and w[1]==int(not same)
  a0=sum(any(w[v]==w[i//4]for v in S-J1)for i,S in enumerate(V))
  b0=sum(any(w[v]==w[i//4]for v in S-J2)for i,S in enumerate(U))
  assert (a0,b0)==((0,8) if same else (4,0))
 print('Actual cross-polarity legacy overlap',n-1,len(H),'sharp fallback counts four/zero and zero/eight')
if __name__=='__main__':main()
