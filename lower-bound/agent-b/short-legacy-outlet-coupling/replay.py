"""Replay the compact polarity using different, five-anchor old donors."""
from itertools import combinations,product
from pathlib import Path
from gzip import decompress
from base64 import b85decode
import json,sys
P=Path(__file__).resolve().parent
A=P.parent/'native-proxy-colour-languages'
if not A.exists():A=P.parent/'native_proxy_colour_languages_checkpoint'
sys.path.insert(0,str(A))
from controls import geom,word
from rotation import edge,edges
def K(U):return set(combinations(sorted(U),2))
def load():return json.loads(decompress(b85decode(''.join((P/'short.b85').read_text().split()))))
def local(d,forward):
 s=dict(d['source']);s['edges']=sorted(set.union(*(edges(q,s['n'])for q in s['pages'])));B=geom(s);word(s,B,9);assert s['n']==12
 # Five universal anchors joined to a literal four-chromatic 7-site body.
 A=set(range(5));U=set(range(5,12));E=B&K(U)
 assert B==K(A)|set(product(A,U))|E
 assert not any(all(w[u-5]!=w[v-5]for u,v in E)for w in product(range(3),repeat=7))
 F=geom(d);word(d,F,9)
 z=d['apex'];M=dict(d['tile_map']);h=d['hinge']
 assert d['n']==21 and z==20 and set(M)==set(range(10)) and len(set(M.values()))==10
 assert [M[x]for x in (0,1,2,3,9)]==[h,12,13,14,z]
 T=[edges(q,10)for q in d['tile']['pages']]
 assert set.union(*T)&K(range(9))==K(range(9))-{(0,1)}
 assert not T[0]&T[1]
 assert d['quiet']==([13]if forward else [13,14])
 assert not any(set(e)&set(d['quiet'])for e in d['pages'][0])
 base=[]
 for i,Q in enumerate(s['pages']):
  def f(u):return 12 if i and u==h else u
  base.append({edge(f(u),f(v))for u,v in Q}|{edge(M[u],M[v])for u,v in T[i]})
 R=edges(d['released'],21);g=edge(d['guard'],z)
 assert R<=set.union(*base) and all(z in e for e in R)
 assert F==(set.union(*base)-R)|{g}
 assert all((base[i]-R)<=edges(q,21)for i,q in enumerate(d['pages']))
 if not forward:assert (14,20)in F
 assert d['old']==list(range(20)) and d['guard'] in set(d['old'])
 # The cut tile requires equal gap ends at eight; reunion recovers B.
 return F,set(d['old'])
def combined(d,G,R,ports):
 p=P/'combined.b85'
 assert p.exists()
 a=json.loads(decompress(b85decode(''.join(p.read_text().split()))))
 n=d['n'];F=geom(a)
 added=edges(a['added'],n);removed=edges(a['withdrawn'],n)
 assert removed<=G and not added&G and F==(G-removed)|added
 q,u,v=ports[0];assert added=={edge(q,u),edge(q,v)}
 essential=K(range(8))|{edge(i,ports[i][2])for i in (0,1)}
 for Y in R:
  for U in Y:essential|={e for e in G if set(e)<=U}
 assert essential<=F
 w=a['equal_word9'];word({'n':n,'word9':w},F-{(0,1)},9)
 assert w[0]==w[1]
 I={u,v};count=lambda w:[sum(any(w[t]==w[i]for t in S[j]-({q}if j==0 else I))for i,S in enumerate(R))for j in (0,1)]
 assert count(w)==[0,2]
 word(a,F,9)
 if 'two_fallback_word9'in a:
  w=a['two_fallback_word9'];word({'n':n,'word9':w},F,9);assert count(w)==[2,0] and w[0]!=w[1]
 print('Both new outlet comparisons actually drawn',n,len(F),'two fallbacks necessary in either state')

 path=P/'alias.b85'
 z=json.loads(decompress(b85decode(''.join(path.read_text().split()))))
 M=z['map'];H=geom(z);assert z['aliased']==[[0,q]] and len(M)==n and M[:8]==list(range(8))
 assert M[q]==0 and len(set(M))==n-1==z['n']
 assert H=={edge(M[a0],M[b0])for a0,b0 in F}
 assert all(len({M[t]for t in S})==len(S)for J in R for S in J)
 R0=[[{M[t]for t in S}for S in J]for J in R];Q0=M[q];I0={M[u],M[v]}
 for mode,k in [('word9_sharp',False),('equal_word9_sharp',True)]:
  w=z[mode];word({'n':z['n'],'word9':w},H-{(0,1)}if k else H,9)
  assert w[0]==0 and w[1]==int(not k) and w[Q0]==w[0]
  Z=[sum(any(w[t]==w[i]for t in G[j]-({Q0}if j==0 else I0))for i,G in enumerate(R0))for j in (0,1)]
  assert Z==([0,2]if k else [1,1])
 print('Forward outlet is now literally a named apex',z['n'],len(H),'sharp (1,1) vs (0,2)')

 path=P/'joint.b85';j=json.loads(decompress(b85decode(''.join(path.read_text().split()))))
 O=j['map'];J=geom(j);assert j['ports']==[[0,q],[3,v]] and O[q]==0 and O[v]==3
 assert O[:8]==list(range(8)) and len(set(O))==n-2==j['n']
 assert J=={edge(O[a0],O[b0])for a0,b0 in F}
 assert all(len({O[t]for t in S})==len(S)for K0 in R for S in K0)
 S0=[[{O[t]for t in S}for S in K0]for K0 in R];I1={O[u],O[v]}
 for mode,k in [('word9_sharp',False),('equal_word9',True)]:
  w=j[mode];word({'n':j['n'],'word9':w},J-{(0,1)}if k else J,9)
  assert w[0]==0 and w[1]==int(not k)
  Z=[sum(any(w[t]==w[i]for t in K0[l]-({O[q]}if l==0 else I1))for i,K0 in enumerate(S0))for l in (0,1)]
  assert Z==([0,2]if k else [1,2])
 print('Two genuine named outlet aliases',j['n'],len(J),'sharp (1,2) vs (0,2)')


def main():
 d=load();F,X=local(d['forward'],True);I,Y=local(d['inverse'],False)
 M=dict(d['local_map']);a=d['forward']['guard'];b=d['inverse']['guard']
 assert M[20]==20 and M[b]==a and len(set(M.values()))==len(M)==21 and set(M.values())&set(range(21))=={20,a}
 L=[X,{M[v]for v in Y}];assert L[0]&L[1]=={a}
 B=[edges(p,21)|{edge(M[u],M[v])for u,v in q}for p,q in zip(d['forward']['pages'],d['inverse']['pages'])]
 B[1]-=B[0];assert B==[edges(q,40)for q in d['local_pages']]
 n=d['n'];G=geom(d);word(d,G,9);assert n==81 and len(G)==409 and K(range(8))<=G
 C=[edges(p,8)for p in d['core']['pages']];R=[];ports=[]
 for i,row in enumerate(d['maps']):
  N=dict(row);assert set(N)==set(range(40)) and len(set(N.values()))==len(N)
  assert N[20]==i and N[a]==(2,4)[i] and set(N.values())&set(range(8))=={N[a],i}
  for j,q in enumerate(B):C[j^i]|={edge(N[u],N[v])for u,v in q}
  R.append([{N[u]for u in U}for U in L]);ports.append([N[13],N[M[13]],N[M[14]]])
 C[1]-=C[0];assert C==[edges(p,n)for p in d['pages']]
 assert ports[0]==d['ports'] and ports[1]==[ports[0][0],ports[0][2],ports[0][1]]
 assert R[0][0]&R[1][0]=={ports[0][0]} and R[0][1]&R[1][1]==set(ports[0][1:])
 assert all(edge(i,ports[i][2])in G for i in (0,1))
 assert set(d['sharp_words'])=={'equal','first','second'}
 for mode,w in d['sharp_words'].items():
  same=mode=='equal';E=G-{(0,1)}if same else G;word({'n':n,'word9':w},E,9)
  assert w[0]==0 and w[1]==int(not same)
  fo=sum(any(w[v]==w[i]for v in S[0]-{ports[0][0]})for i,S in enumerate(R))
  inv=sum(any(w[v]==w[i]for v in S[1]-set(ports[0][1:]))for i,S in enumerate(R))
  assert (fo,inv)==((0,2)if same else (1,0))
 print('Native polarity using five-anchor legacy donors',n,len(G),'sharp (1,0) vs (0,2)')
 combined(d,G,R,ports)
if __name__=='__main__':main()
