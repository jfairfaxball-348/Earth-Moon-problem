"""Portable replay for a biplanar clique with two different old hue supports."""
from pathlib import Path
from collections import Counter
from itertools import combinations
import base64,gzip,json

def ed(u,v):return tuple(sorted((u,v)))
def clique(X):return set(combinations(sorted(X),2))
def planar(n,P,R):
 assert len(R)==n and all(len(set(A))==len(A) for A in R)
 darts={(u,v) for u,A in enumerate(R) for v in A}
 assert darts=={e for u,v in P for e in ((u,v),(v,u))}
 unseen=set(range(n))
 while unseen:
  root=min(unseen);unseen.remove(root);V=[root]
  for a in V:
   for b in R[a]:
    if b in unseen:unseen.remove(b);V.append(b)
  if len(V)==1:continue
  D={e for e in darts if e[0] in V};m=len(D)//2;f=0
  while D:
   a=b=min(D);f+=1
   while b in D:
    D.remove(b);u,v=b;L=R[v];b=(v,L[(L.index(u)-1)%len(L)])
   assert a==b
  assert len(V)-m+f==2


def body(F,V):
 S={u for u in V if all(ed(u,v) in F for v in V-{u})}
 R=V-S;assert len(V)==11 and len(S)==6 and len(R)==5
 assert clique(S)|{ed(a,b) for a in S for b in R}<=F
 E=F&clique(R);assert len(E)==5 and all(sum(u in f for f in E)==2 for u in R)
 # A simple 2-regular graph on five sites is exactly C5.
 return clique(V)&F

def pages(d):
 n=d['n'];P=[set(map(tuple,p)) for p in d['pages']];E=set.union(*P)
 assert len(P)==len(d['rot'])==2 and not P[0]&P[1]
 assert all(0<=a<b<n for a,b in E)
 assert E==set(map(tuple,d['edges']))
 for p,r in zip(P,d['rot']):planar(n,p,r)
 return E

def word(d,E,w):
 n=d['n'];assert len(w)==n and set(w)==set(range(9))
 assert all(w[u]!=w[v] for u,v in E)

def graft(d):
 F=pages(d);assert d['n']==25 and len(F) in (126,127)
 A=[set(range(11)),set(range(14,25))]
 assert all(len(body(F,U))==50 for U in A)
 T=set(d['quartet']);S={r:set(H) for r,H in d['alias_guards']}
 for (r,H),U in zip(S.items(),A):
  assert len(H)==2 and H<=U and r not in U
  assert all(ed(r,u) in F for u in U-H)
  assert all(ed(r,u) not in F for u in H)
 assert len(T)==4 and set(S)<=T
 # Every absent edge of the marked quartet is a two-hole inequality:
 # one endpoint's hue is in its holes, and the other sees both.
 for r,s in clique(T)-F:
  assert any(a in S and all(ed(b,z) in F for z in S[a]) for a,b in ((r,s),(s,r)))
 word(d,F,d['word9'])
 return F,T,S

def exterior(d):
 B,T,S=graft(d['base']);E=pages(d);assert d['n']==29 and len(E)==149
 L=set(d['exterior']);assert L==set(range(25,29))
 assert B=={f for f in E if max(f)<25}
 assert clique(L)<=E
 for x in L:
  H={u for u in range(25) if ed(u,x) in E}
  assert all(u in H or (u in S and S[u]<=H) for u in T)
 word(d,E,d['word9'])
 return E,T|L

def master(d):
 K,R=exterior(d['base']);E=pages(d);n=d['n'];assert n==31 and len(E)>=166
 assert K=={f for f in E if max(f)<29} and d['refs']==sorted(R) and len(R)==8
 x,y=d['reserved'];assert (x,y)==(29,30) and (x,y) in E
 word(d,E,d['word9']);word(d,E-{(x,y)},d['before']);assert d['before'][x]==d['before'][y]
 V=lambda u,c:1+9*u+c
 M=[[V(u,c) for c in range(9)] for u in range(n)]
 M.extend([-V(u,c),-V(u,b)] for u in range(n) for c,b in combinations(range(9),2))
 M.extend([-V(u,c),-V(t,c)] for u,t in sorted(E) for c in range(9))
 M.extend([V(u,c)] for c,u in enumerate(d['refs']))
 for j,w in sorted(d['exact_ordered_modes'].items()):
  a,b=map(int,j.split(','));assert (w[x],w[y])==(a,b)
  word(d,E,w);assert [w[u] for u in d['refs']]==list(range(8))
  M.append([-V(x,a),-V(y,b)])
 return M

def link_case(z):
 a=z['graph'];E=set(map(tuple,a['edges']));n=a['n'];V=set(range(n));w=a['word10']
 assert len(w)==n and set(w)==set(range(10)) and all(w[u]!=w[v]for u,v in E)
 k=2 if n==19 else 3
 assert all(clique(A)&E for A in combinations(range(n),k+1)) and n>9*k
 t=z['screen'];assert t['kind']=='linking-lemma'
 r=t['root'];Y=set(t['clique']);assert len(Y)==8 and r not in Y and clique(Y)<=E
 C=V-Y-{r};Q={j:X for j,X in t['identification_witnesses']}
 assert set(Q)=={j for j in Y if ed(j,r) not in E} and Q
 K={f for f in E if set(f)<=C}
 for j,X in Q.items():
  H=K|{ed(r,u)for u in C if ed(r,u) in E or ed(j,u)in E}
  I=set(X['vertex']);assert I<=C|{r}
  if X['kind']=='K9':
   assert len(I)==9 and clique(I)<=H
  else:
   assert X['kind']=='Euler' and len(I)>=3 and len(clique(I)&H)==X['m']>6*len(I)-12
 print('Independent labelled linking obstruction',z['case'],n,len(E))

if __name__=='__main__':
 import argparse,subprocess,tempfile
 P=Path(__file__).parent
 d=json.loads(gzip.decompress(base64.b64decode((P/'frames.b64').read_bytes())))
 C=argparse.ArgumentParser(description=__doc__)
 C.add_argument('--emit',type=Path)
 C.add_argument('--checker')
 a=C.parse_args()
 for z in d['alternate']:graft(z)
 for z in d['linking']:link_case(z)
 q=d['held'];F=master(q);L=[len(q['exact_ordered_modes']),q['n'],len(q['edges'])]
 D=f"p cnf {9*q['n']} {len(F)}\n"+''.join(' '.join(map(str,p))+' 0\n' for p in F)
 if a.emit:a.emit.write_text(D)
 if a.checker:
  with tempfile.TemporaryDirectory()as tmp:
   R=Path(tmp);inF=R/'master.cnf';outF=R/'modes.drat'
   inF.write_text(D)
   outF.write_bytes(gzip.decompress(base64.b64decode((P/'proof.b64').read_bytes())))
   z=subprocess.run([a.checker,str(inF),str(outF)],capture_output=True,text=True,check=True)
   assert 's VERIFIED' in z.stdout
   print('Independent DRAT proved no unlisted ordered hue mode.')
 print('Verified native alternate comparisons and held-edge palette words:',L)
