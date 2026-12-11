"""Portable replay of proved rank-nine donors and literal two-sheet rotations."""
import itertools as I,json
from pathlib import Path
from rotation_replay import verify_pages
D=Path(__file__).parent
def K(U):return set(I.combinations(sorted(U),2))
def proper(F,w):return all(w[u]!=w[v]for u,v in F)
def words(n,F,k,once=False):
 N=[set()for _ in range(n)]
 for u,v in F:N[u].add(v);N[v].add(u)
 S=sorted(range(n),key=lambda u:(-len(N[u]),u));W=[-1]*n
 def extend(j,ct):
  if j==n:yield tuple(W);return
  u=S[j];C={W[v]for v in N[u]}
  for a in range(min(k,ct+1)):
   if a in C:continue
   W[u]=a;yield from extend(j+1,max(ct,a+1))
  W[u]=-1
 return next(extend(0,0),None) if once else list(extend(0,0))
def critical(z,E):
 n=z['n'];w=z.get('all_eight_deletions',z.get('eight_deletion_words'));assert len(w)==len(E)
 assert all(len(c)==n and all(0<=h<8 for h in c)and proper(E-{f},c)
            for f,c in zip(sorted(E),w))
source,parents,cores=json.loads((D/'drawings.json').read_text())
P=verify_pages(source);F=set.union(*P)
assert len(F)==56 and source['n']==12 and proper(F,source['word'])
assert not words(12,F,8,True)
assert all(K(X)&F for X in I.combinations(range(12),3))
assert sum(sum(u in f for f in F)==11 for u in range(12))==5
critical(source,F)
print('12/56 source: exact nine, alpha two, edge-critical; pages',list(map(len,P)))
oldlabels=parents[0]['source_labels'];assert len(oldlabels)==11
M=dict(zip(oldlabels,range(11)))
old={(M[u],M[v]) for u,v in F if u in M and v in M}
assert len(old)==45
W=words(11,old,8);assert len(W)==16
for i,(z,y)in enumerate(zip(parents,cores),1):
 P=verify_pages(z);G=set.union(*P);QQ=verify_pages(y);T=set.union(*QQ)
 assert z['n']==y['n']==13 and z['source_labels']==oldlabels
 a,b=map(set,z['old_neigh'])
 assert len(a)==len(b)==8
 assert G==old|{(u,11)for u in a}|{(u,12)for u in b}|{(11,12)}
 assert len(G)==62 and T<=G
 L=[]
 for c in W:
  x=set(range(8))-{c[u]for u in a};v=set(range(8))-{c[u]for u in b}
  assert not any(a!=b for a in x for b in v)
  L.append('one/both empty' if not x or not v else 'equal singleton')
 # Every possible old eight-colour partition is checked above; its two
 # attached lists cannot give different colours to the actual last edge.
 assert proper(G,z['word']) and set(z['word'])==set(range(9))
 assert not words(13,T,8,True) and proper(T,y['word']) and set(y['word'])==set(range(9))
 critical(y,T)
 assert all(K(X)&T for X in I.combinations(range(13),3))
 assert not any(K(X)<=T for X in I.combinations(range(13),9))
 print('parent',i,'13/62',list(map(len,P)),L.count('equal singleton'),'equal-singleton blocks,',L.count('one/both empty'),'empty-list blocks;',
       f'core 13/{len(T)}',list(map(len,QQ)),'exact nine and edge-critical')
