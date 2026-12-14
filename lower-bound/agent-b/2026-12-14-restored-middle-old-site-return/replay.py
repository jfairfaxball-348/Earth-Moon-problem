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

def check(d,b,S,W):
 n=d['n']; assert n==42; E,P=draw(d); old={f for f in E if f[1]<39}
 A=rank9(b)
 q=b['bases'][0];R=rank9(q['bases'][1]);M={int(x):y for x,y in q['mapping'].items()}
 assert {e(M[a],M[b])for a,b in R}<=old
 assert old in [(A-{(6,8),(34,37)})|{(6,16)},(A-{(6,8),(34,37)})|{(6,16),(23,28)}]
 assert all(len(U)==8 and set(U)<=set(range(39))for U in S)
 J={(39,40),(40,41)};h=(2,41)
 assert h not in join([41],S[2])
 assert E==old|J|{h}|set.union(*(join([v],U)for v,U in enumerate(S,39)))
 def words(w):
  proper(old,39,w,9)
  L=[set(range(9))-{w[v]for v in U}for U in S]
  L[2]-={w[2]}
  return L
 def extend(L,links):
  return any(all(z[a]!=z[b]for a,b in links)for z in I.product(*L))
 for i,w in enumerate(W):
  L=words(w)
  assert not extend(L,[(i,i+1)]) and extend(L,[(1-i,2-i)])
 L=words(d['strict'])
 assert len(L[0])==len(L[2])==1 and L[0]!=L[2] and L[1]==L[0]|L[2]
 assert extend(L,[(0,1)]) and extend(L,[(1,2)]) and not extend(L,[(0,1),(1,2)])
 w=d['held_open_word'];proper(E-{h},n,w,9);assert w[2]==w[41]
 print('native exact-nine:',n,len(E),list(map(len,P)),'two distinct pair vetoes, strict joint veto, and new old-site return')
if __name__=='__main__':
 d=json.loads(Path(__file__).with_name('graph.json').read_text())
 for g in d['charts']:check(g,d['base'],d['supports'],d['pair_words'])
