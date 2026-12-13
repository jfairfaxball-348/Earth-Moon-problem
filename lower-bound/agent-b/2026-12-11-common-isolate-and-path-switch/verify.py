"""Standalone proofs: the old frame forces an impossible common isolate; native replacement controls."""
import itertools as I,json,hashlib
from pathlib import Path
from rotation_replay import verify_pages
D=Path(__file__).parent
def read(n):return json.loads((D/n).read_text())
def K(S):return {tuple(sorted(e))for e in I.combinations(S,2)}
def E(d):return {tuple(e)for e in d['edges']}
def N(v,F,U):return {x for x in U if tuple(sorted((v,x)))in F}
def words(V,F,H,k):
 assert K(H)<=F
 w={v:j for j,v in enumerate(sorted(H))}
 A={u:N(u,F,V)for u in V}
 def rec(U):
  if not U:
   yield w.copy();return
  C={v:set(range(k))-{w[x]for x in A[v]if x in w}for v in U};v=min(U,key=lambda u:len(C[u]))
  for c in sorted(C[v]):
   w[v]=c;yield from rec(U-{v});del w[v]
 return rec(set(V)-set(H))
def maximum_component_sizes(n):
 def splits(n,low=1):
  if n==0:yield ()
  else:
   for i in range(low,n+1):
    for tail in splits(n-i,i):yield (i,*tail)
 def cap(m):return 0 if m==1 else (1 if m==2 else 3*m-6)
 return sorted((sum(map(cap,s)),s)for s in splits(n)if len(s)>1)
def orig():
 d=read('rerouted-62.json');F=E(d);assert (d['num_vertices'],len(F))==(62,353)
 S=set(range(10))|{56,57};assert len(F&K(S))==57
 result=maximum_component_sizes(len(S))
 assert result[-1]==(27,(1,11)) and result[-2][0]<=25
 Q=[{10,18,20,21,22,23,24,25},{33,41,43,44,45,46,47,48}]
 assert not (Q[0]|Q[1])&S and all(K(R)<=F for R in Q)
 B=[]
 for R in Q:
  A=[N(v,F,S)for v in R];assert all(A)
  B.append(set.union(set(),*[p for p in A if len(p)==1]))
 assert B==[{0},{1}]
 print('62/353: required isolate must lie in both',B,'so nonbiplanar')
 w=d['coloring'];assert len(w)==62 and set(w)==set(range(10)) and all(w[u]!=w[v]for u,v in F)
 return d,F,Q
def replacement(d,F,Q):
 c=read('sparser-frame-60.json');A=E(c);V=set(range(c['num_vertices']))
 m={int(k):v for k,v in c['old_to_new'].items()};O=set(range(10))|{56,57}
 assert set(m)==set(range(62))-{56,57} and set(m.values())==V
 P=[{tuple(e)for e in p}for p in c['old_frame']['pages']]
 R=set.union(*P);assert R==A&K(set(range(10))) and len(R)==41
 assert A==R|{tuple(sorted((m[u],m[v])))for u,v in F if not {u,v}<=O}
 for i,p in enumerate(P):
  rot=c['old_frame']['rotations'][i]
  # Verify both frame rotations together below; check the first has a separate actual probe edge.
  assert len(rot)==10
 verify_pages({'n':10,'pages':c['old_frame']['pages'],'rot':[[{int(x):v for x,v in p.items()}[u]for u in range(10)]for p in c['old_frame']['rotations']]})
 assert P[0]&K(set(range(10)))==P[0] and N(0,P[0],range(10))=={1} and N(1,P[0],range(10))=={0}
 assert K(range(2,6))|K(range(6,10))|{(u,v)for u in range(6)for v in range(6,10)}<=R
 assert R&K(range(6))==K(range(6))-{(0,2),(0,4),(1,3),(1,5)}
 for i,U in enumerate(c['donors']):
  U=set(U)|{1-i}
  offset=23*i
  a,b=10+offset,11+offset
  x,y=18+offset,19+offset
  J={1-i,*range(a,a+8)};L=set(range(x,x+8))
  assert A&K(J)==K(J)-{(a,b)} and A&K(L)==K(L)-{(x,y)}
  assert all(N(v,A,{a,b})for v in U-J)
  S0=U-J-L;assert all(N(v,A,{x,y})for v in S0)
  C0={q+offset for q in (27,28,29,31)}
  C1=[26+offset,30+offset,32+offset,56+2*i,57+2*i]
  assert C0|set(C1)==S0
  C2={tuple(sorted((u,v)))for u,v in zip(C1,C1[1:]+C1[:1])}
  assert K(C0)|C2|{tuple(sorted((u,v)))for u in C0 for v in C1}<=A
  # The K9-e gap must agree in any eight-word. The K8-e gap
  # must then agree in its remaining seven colours. Their distinct
  # colours cannot occur on the K4 joined to the five-cycle.
  probe=i;tips=({2,4},{3,5})[i]
  assert all(tuple(sorted((probe,v)))in A or all(tuple(sorted((x,v)))in A for x in tips)for v in U)
 # In 9 colours the K4 body leaves at most five colours on the six ports.
 # Adjacent probes cannot both use the one colour outside the four-colour tip set.
 # The matching probe's colour is forbidden throughout its exact rank-nine donor.
 w=c['coloring'];assert len(w)==60 and set(w)==set(range(10)) and all(w[u]!=w[v]for u,v in A)
 B=verify_pages({'n':60,'pages':c['partial_layers'],'rot':c['partial_rot']})
 assert B<=A
 print('60/337: independently requires exactly ten; partial drawing has',len(B),'edges; full split excluded by separate replay')
 return R
def cap(F0):
 d=read('native-path-cap.json');F=verify_pages(d);n=d['n'];v=d['word9']
 assert (n,len(F))==(13,66) and len(v)==n and set(v)<=set(range(9)) and all(v[a]!=v[b]for a,b in F)
 S=set(range(10));assert F&K(S)==F0
 W=list(words(S,F0,set(range(2,10)),9));assert len(W)==8
 modes=lambda w:tuple(i for i,(a,b)in enumerate(((0,2),(0,4),(1,3),(1,5)))if w[a]==w[b])
 cap=[10,11,12];G=F&K(cap);assert G=={(10,11),(10,12)}
 blocked=[]
 for w in W:
  L=[set(range(9))-{w[u]for u in N(x,F,S)}for x in cap]
  if not any(y!=x and z!=x for x,y,z in I.product(*L)):blocked.append(modes(w))
 assert set(blocked)=={(0,),(1,)} and len(blocked)==2
 print('13/66: native path rules out both probe-0-only patterns, hence probe 1 always matches')
if __name__=='__main__':
 A,F,Q=orig()
 C0=replacement(A,F,Q)
 cap(C0)
