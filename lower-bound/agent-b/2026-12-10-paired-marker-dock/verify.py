"""Pure standard-library replay of actual paired-marker shells."""
import itertools as I,json
from pathlib import Path
from rotation_replay import verify_pages,edge

def antichain(E,W,k):
 return [s for s in I.combinations(sorted(W),k)if not any(e in E for e in I.combinations(s,2))]

def kuratowski(P):
 A={}
 for a,b in P:A.setdefault(a,set()).add(b);A.setdefault(b,set()).add(a)
 while True:
  z=next((t for t,L in A.items()if len(L)==2),None)
  if z is None:break
  a,b=sorted(A.pop(z));A[a].remove(z);A[b].remove(z)
  if b in A[a]:return False
  A[a].add(b);A[b].add(a)
 if len(A)==5:return all(len(X)==4 for X in A.values())
 if len(A)!=6:return False
 for G0 in I.combinations(sorted(A),3):
  G=set(G0);H=set(A)-G
  if all(A[u]==H for u in G) and all(A[u]==G for u in H):return True
 return False

def colouring(E,w,n):
 return len(w)==n and all(0<=u<9 for u in w)and all(w[a]!=w[b]for a,b in E)

def prove_shell(d):
 E=verify_pages(d);n=d['n'];M=set(d['marks']);U=set(range(n))-M
 assert M==set(range(17)) and not antichain(E,M,3)
 assert colouring(E,d['word9'],n)
 if 'guards' in d:
  G=set(d['guards']);assert U==G and len(G)==4 and not any(e in E for e in I.combinations(sorted(G),2))
  assert all(any(edge(m,u)in E for u in G)for m in M)
  # 17 marks alpha two force all nine classes to touch M. Hence
  # one hue on all four terminals impossible; replay all other states.
  states=d.get('states',{});assert states.get('0000','not registered')is None
  valid=set()
  for w,x in states.items():
   if w=='0000':continue
   assert colouring(E,x,n)
   z={};code=''.join(str(z.setdefault(x[u],len(z)))for u in d['guards'])
   assert code==w;valid.add(w)
  assert len(valid)==14
  print('four guards',n,len(E),'fourteen proper nine-colour partitions')
  return
 S=set();Z=set();P=[set(map(tuple,p))for p in d['pages']]
 for H,bb,h in d['groups']:
  H=set(H);assert H and not H&S;S|=H
  a,b=bb;assert not Z&{a,b} and a<b;Z|={a,b}
  assert (a,b)in P[h]
  assert all((edge(m,a)in E)==(m in H)==(edge(m,b)in E)for m in M)
 assert S==M and len(Z)==8
 r=tuple(d['reserve']);a,b=r
 assert r in P[d['reserve_owner']] and d['before'][a]==d['before'][b]
 assert colouring(E-{r},d['before'],n)
 tri=d.get('tri',[])
 if not tri:return
 assert len(tri)==3 and set(I.combinations(sorted(tri),2))<=P[d['tri_page']]
 selectors=[frozenset(s)for s in antichain(E,Z,4)]
 assert len(selectors)==8 and not set.intersection(*(set(x)for x in selectors))
 assert all(x&y for x,y in I.combinations(selectors,2))
 mates=set(next(v for v in G if v not in tri)for _,G,_ in d['groups']if set(G)&set(tri))
 assert len(mates)==3 and not any(e in E for e in I.combinations(sorted(mates),2))
 # The only three-guard set that meets each independent selector twice.
 contacts=[set(Q)for Q in I.combinations(sorted(Z),3)if all(len(set(Q)&W)>=2 for W in selectors)]
 assert contacts==[mates] and not any(all(len(set(Q)&W)>=2 for W in selectors)for Q in I.combinations(sorted(Z),2))
 if 'dock' in d:
  assert U==Z|{d['dock']} and set(d['mates'])==mates
  assert {v for v in Z if edge(v,d['dock'])in E}==mates
 else:
  assert U==Z
  if 'fixed_owner_cuts' in d:
   missing=set(I.combinations(sorted(mates),2))
   D={(h,tuple(g)):list(map(tuple,F))for h,g,F in d['fixed_owner_cuts']}
   assert set(D)==set(I.product((0,1),missing))
   for (h,g),F in D.items():
    assert g not in P[h] and set(F)<=P[h]|{g} and g in F
    assert kuratowski(F)
 print('paired triangle or dock',n,list(map(len,d['pages'])),'selectors',len(selectors),'dock',d.get('dock'))
if __name__=='__main__':
 D=json.loads(Path(__file__).with_name('certificate.json').read_text())
 for Q in D.values():
  for d in Q:prove_shell(d)
 for d in D['docks']:
  start=next(q for q in D['triangles']if q['source']==d['source']and q['groups']==d['groups'])
  A=[set(map(tuple,q))for q in start['pages']];B=[set(map(tuple,q))for q in d['pages']]
  assert (A[0]|A[1])=={(a,b)for a,b in B[0]|B[1]if b<25}
  assert sorted((A[0]-B[0])|(A[1]-B[1]))==list(map(tuple,d['flips']))
  assert d['reserve_owner']==start['reserve_owner'] and d['reserve']==start['reserve']

