from pathlib import Path
from itertools import combinations
from base64 import b85decode
from gzip import decompress
import json,sys,importlib.util
P=Path(__file__).resolve().parent
M=P.parent/'literal-anchor-mouth'/'replay.py'
if not M.exists():M=P.parent/'literal_anchor_mouth_checkpoint'/'replay.py'
spec=importlib.util.spec_from_file_location('literal_mouth_replay',M)
L=importlib.util.module_from_spec(spec);spec.loader.exec_module(L)
K,Ledge,E,sh,geom,word=L.K,L.edge,L.edges,L.sheet,L.geom,L.word

def gword(n,es,w,k):word(dict(n=n,word9=w),es,k)
def Q(d):return [E(T,d['n'])for T in d['pages']]
def hinge(d):
 n=d['n'];F=geom(d);word(d,F,9);H=d['source'];Old=L.old(H)
 assert (n,len(F))==(31,146)
 A=Q(d);T=[E(t,9)for t in d['tile']]
 assert not T[0]&T[1] and set.union(*T)==K(range(9))-{(0,1),(2,3)}
 A0=[t.copy()for t in T];U=set(range(9))
 for i,(G,h) in enumerate(zip(d['legacy_maps'],d['hinges'])):
  M=list(map(dict,G));B=set(M[0].values())-{M[0][h]}
  assert B.isdisjoint(U)and len(B)==11
  U|=B
  assert set(M[0])==set(M[1])==set(range(12))
  assert [M[0][h],M[1][h]]==[[3,2],[0,1]][i]
  assert all(M[0][u]==M[1][u]for u in range(12)if u!=h)
  assert all(len(set(p.values()))==12 for p in M)
  for j in (0,1):
   A0[j]|={Ledge(M[j][u],M[j][v])for u,v in H['pages'][j^(d['second_swap'] if i else 0)]}
 assert A==A0 and U==set(range(n))
 # Eight colours on the cut K9 must collapse one missing pair. That
 # would give an eight-colouring of the corresponding intact old H.
 S=d['socket'];assert S==[dict(d['legacy_maps'][0][0])[v]for v in H['socket']]
 R=K(S)|{Ledge(u,n)for u in S}
 assert d['quiet']==2 and d['quiet_page']==0 and all(2 not in e for e in A[0])
 for j,t in enumerate(A):sh(n+1,t|R,d['mouth_rot'][j])
 e=(2,3);assert d['held_page']==0 and e not in F
 sh(n,A[0]|{e},d['held_rot'])
 w=d['equal_word9'];gword(n,F,w,9);assert w[2]==w[3]
 w=d['held_word9'];gword(n,F|{e},w,9);assert w[2]!=w[3]

def shared_hinge(d):
 F=geom(d);word(d,F,9);A=L.core(d['core']);n=d['n'];q=d['shared']
 seen=set(range(8));D=[]
 for i,(j,row) in enumerate(zip((d['first'],d['second']),d['maps'])):
  hinge(j);M=dict(row);V=set(M.values());assert len(V)==len(M)==j['n']and M[2]==q
  S={M[k]for k in j['socket']};assert S<=set(range(8))and len(S)==3
  assert (V-{q})&seen==S
  seen|=V
  for t,r in enumerate(j['pages']):A[i^t]|={Ledge(M[u],M[v])for u,v in r}
 A[1]-=A[0];assert A==Q(d)and seen==set(range(n))and(n,len(F))==(63,314)
 assert {i for i in range(8)if Ledge(i,q)in F}==set(d['literal_guards'])=={1,4}
 assert set(map(int,d['outlet_words']))==set(range(9))-{1,4}
 for k,w in d['outlet_words'].items():gword(n,F,w,9);assert w[:8]==list(range(8))and w[q]==int(k)
 print('Shared original quiet hinge, exact seven-hue menu and local held edge',n,len(F))

def compact(C):
 B=L.load('mouths.b85')['shared'];q=B['outlet'];F0=geom(B)
 d=C['menu'];F=geom(d);word(d,F,9);n=d['n'];assert (n,len(F))==(37,201)
 assert F==F0|E(d['added'],n)and all(q in e and e[0]<8 for e in d['added'])
 G={i for i in range(8)if Ledge(q,i)in F};assert G==set(range(8))-{5}
 # Adding only guards erases hues, without disturbing words on survivors.
 for k in (5,8):
  w=B['outlet_words'][str(k)];gword(n,F,w,9);assert w[:8]==list(range(8))and w[q]==k
 s=C['alias_source'];Es=geom(s);assert F0<=Es<=F
 j=C['alias'];M=j['map'];U=geom(j);word(j,U,9);N=j['n']
 assert (N,len(U),j['alias'])==(36,194,[5,q])
 assert M[:8]==list(range(8))and M[q]==5 and len(M)==n
 assert U=={Ledge(M[a],M[b])for a,b in Es}and all(M[a]!=M[b]for a,b in Es)
 assert all(len({M[v]for _,v in h})==len(h)for h in B['maps'])
 w=j['equal_word9'];gword(N,U-{(0,1)},w,9);assert w[0]==w[1]
 print('Actual seven guard outlets, exact pair of hues',n,len(F))
 print('Quiet outlet identified with a real old name; both words',N,len(U))

if __name__=='__main__':
 C=json.loads(decompress(b85decode(''.join((P/'pack.b85').read_text().split()))))
 compact(C);shared_hinge(C['hinge'])
