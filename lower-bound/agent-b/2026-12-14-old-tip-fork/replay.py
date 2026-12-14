from pathlib import Path
import json,itertools as I

def e(a,b):return tuple(sorted((a,b)))
def K(V):return set(I.combinations(sorted(V),2))
def join(A,B):return {e(a,b)for a,b in I.product(A,B)}
def proper(E,n,w,k):
 assert len(w)==n and all(0<=a<k for a in w)
 assert all(w[u]!=w[v]for u,v in E)
def rot(P,R,n):
 assert len(R)==n and all(len(x)==len(set(x))for x in R)
 T={(u,v)for u,N in enumerate(R)for v in N}
 assert T=={(a,b)for u,v in P for a,b in ((u,v),(v,u))}
 C=set(range(n));U=set(T)
 while C:
  j=min(C);S={j};C.remove(j);Q=[j]
  for v in Q:
   for u in R[v]:
    if u in C:C.remove(u);S.add(u);Q.append(u)
  if len(S)==1:continue
  F=0;E0=sum(len(R[v])for v in S)//2
  for v in S:
   for u in R[v]:
    if (v,u) not in U:continue
    F+=1;t=(v,u);i,j=t
    while (i,j) in U:
     U.remove((i,j));i,j=j,R[j][(R[j].index(i)-1)%len(R[j])]
    assert (i,j)==t
  assert len(S)-E0+F==2
 assert not U


def draw(d):
 n=d['n'];E=set(map(tuple,d['edges']));P=[set(map(tuple,p))for p in d['pages']]
 assert all(0<=a<b<n for a,b in E) and len(E)==len(d['edges'])
 assert len(P)==2 and not P[0]&P[1] and P[0]|P[1]==E
 for p,r in zip(P,d['rot']):rot(p,r,n)
 proper(E,n,d['word9'],9)
 return E,P

G={13,14}
def rank9(d):
 n=d['n'];V=set(range(n));F,_=draw(d)
 assert K(G)|join(G,V-G)<=F
 if 'bases' not in d:
  assert n==15
  X={e for e in F if e[1]<13}
  if 'complement' in d:
   C=set(map(tuple,d['complement']))
   assert C==K(range(13))-X
   # 13 old sites with independence <=2 require seven colours.
   assert all(not K(a)<=C for a in I.combinations(range(13),3))
  else:
   L=set(range(7));R={0,*range(7,13)}
   assert X==(K(L)-{(0,1)})|(K(R)-{(0,7)})|{(1,7)}
   # In six colours the missing pairs both identify to 0;
   # the real edge 1--7 then cannot be coloured.
  return F
 a,b=d['bases'];A=rank9(a);B=rank9(b);M={int(x):y for x,y in d['mapping'].items()}
 assert set(M)==set(range(b['n'])) and len(set(M.values()))==b['n']
 z,=set(d['shared'])-G
 L=set(range(a['n']))
 assert set(M.values())&L==G|{z} and set(M.values())|L==V and {M[g]for g in G}==G
 f,h=map(tuple,d['removed']);assert f in A and h in B and z in f and z in {M[v]for v in h}
 u,=set(f)-{z};v,={M[v]for v in h}-{z}
 bridge=e(u,v);assert bridge==tuple(d['bridge']) and {u,v,z}.isdisjoint(G)
 assert F==(A-{f})|{e(M[x],M[y])for x,y in B-{h}}|{bridge}
 # In eight colours both cut donors force their missing ends to match.
 # Those equalities share z, contradicting the real bridge u--v.
 return F

def check(d,b):
 E0=rank9(b);E,P=draw(d);n=d['n'];assert n==41 and b['n']==39 and len(E)==219
 tip,center,old=d['path'];assert {tip,center}=={39,40} and old<39
 X,Y=map(set,d['supports']);assert all(len(S)==8 and S<=set(range(39)) for S in (X,Y))
 assert old not in Y
 h=e(tip,center);g=e(center,old)
 assert E==E0|join([tip],X)|join([center],Y)|{h,g}
 w,z=d['old_words'];proper(E0,39,w,9);proper(E0,39,z,9)
 palate=lambda w,S:set(range(9))-{w[u]for u in S}
 assert palate(w,X)==palate(w,Y)=={8} and w[old]!=8
 assert palate(z,Y)=={8} and 0 in palate(z,X) and z[old]==8
 def word(old_word,tip_hue):
  q=old_word+[0,0];q[tip]=tip_hue;q[center]=8
  return q
 proper(E-{h},n,word(w,8),9)
 proper(E-{g},n,word(z,0),9)
 # Under the first old word h alone conflicts; under the second g alone conflicts.
 print('native exact-nine, genuinely shared comparison at old site',old,list(map(len,P)))
if __name__=='__main__':
 d=json.loads(Path(__file__).with_name('graph.json').read_text())
 for q in d['charts']:check(q,d['base'])
