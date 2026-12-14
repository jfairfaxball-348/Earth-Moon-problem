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
def has8(V,E):
 J={v:{b if a==v else a for a,b in E if v in (a,b)}for v in V}
 W={}
 def step(q):
  if len(W)==len(V):return True
  z={v:{W[u]for u in J[v]if u in W}for v in V if v not in W};v=max(z,key=lambda v:(len(z[v]),len(J[v]),-v))
  for c in range(min(8,q+1)):
   if c in z[v]:continue
   W[v]=c
   if step(max(q,c+1)):return True
   W.pop(v)
  return False
 return step(0)
def geom(d):
 n=d['n'];E=set(map(tuple,d['edges']));P=[set(map(tuple,p))for p in d['pages']]
 assert len(E)==len(d['edges']) and all(0<=u<v<n for u,v in E)
 assert len(P)==len(d['rot'])==2 and not(P[0]&P[1]) and P[0]|P[1]==E
 for a,b in zip(P,d['rot']):rot(a,b,n)
 proper(E,n,d['word9'],9)
 return E,P
def named(E,H,Q,s):
 assert s in H and not any(e(s,v)in E for v in Q)
 assert all(any(e(u,v)in E for v in Q)for u in H if u!=s)
 F={a for a in E if set(a)<=set(H)}
 assert not has8(sorted(H),F)
 # If Q uses one hue, that hue is excluded at every old vertex
 # except s. The floor needs nine colours, so s must use it.
def normal(W):
 M={}
 return tuple(M.setdefault(c,len(M))for c in W)
def single(d):
 E,P=geom(d);assert(d['n'],len(E),list(map(len,P)))==(16,78,[36,42])
 Q=d['probes'];H=list(range(d['old_n']));named(E,H,Q,d['name'])
 assert len({v for v in Q if all(v not in e for e in P[0])})==2
 assert len({d['word9'][u]for u in Q})==1
 print('native named selector with two quiet probes')
def double(d):
 E,P=geom(d);assert(d['n'],len(E),list(map(len,P)))==(29,153,[75,78])
 Q=d['reads'];h=tuple(d['held']);assert h==e(*d['derived']) and h in P[d['owner']]
 Hs=[d['rank_old0'],d['rank_old1']];S=[set(map(tuple,d['source_0'])),set(map(tuple,d['source_1']))]
 assert not set(Hs[0])&set(Hs[1]) and E==S[0]|S[1]|{h}
 for i in range(2):
  named(S[i],Hs[i],Q,d['derived'][i])
  assert all(set(q)<=set(Hs[i]+Q)for q in S[i])
 # Shared Q unanimous implies both named holes match; the held edge
 # is exactly the actual comparison between those names.
 pre=d['phase_word'];proper(E-{h},d['n'],pre,9);assert pre[h[0]]==pre[h[1]]
 assert len({pre[u]for u in Q})==1
 T=[]
 for k,w in d['port_table']:
  proper(E,d['n'],w,9);assert normal(w[u]for u in Q)==tuple(k);T.append(tuple(k))
 assert set(T)=={(0,0,1),(0,1,0),(0,1,1),(0,1,2)}
 print('native opposed quiet selectors; exact not-all-equal on three actual probes')
def fan(d):
 E,P=geom(d);assert(d['n'],len(E),list(map(len,P)))==(20,90,[41,49])
 H=list(range(d['old_n']));m=d['real_shared_probe'];Q=d['groups'];S=d['names']
 assert len(Q)==len(S)==len(set(S))==3 and all(len(p)==3 and m in p for p in Q)
 assert all(set(a)&set(b)=={m}for a,b in I.combinations(Q,2))
 for A,s in zip(Q,S):named(E,H,A,s)
 # At most one group can be unanimous: each has the hue of m and
 # would require a different unique old holder of the same hue.
 T=[]
 for j,w in d['mode_words']:
  proper(E,d['n'],w,9)
  assert [i for i,p in enumerate(Q)if len({w[u]for u in p})==1]==([]if j==-1 else[j]);T.append(j)
 assert set(T)=={-1,0,1,2}
 h=tuple(d['held']);w=d['phase_word'];assert h in E
 proper(E-{h},d['n'],w,9);assert w[h[0]]==w[h[1]]
 assert [i for i,p in enumerate(Q)if len({w[u]for u in p})==1]==[0,2]
 print('one shared floor; three live named groups; exact at-most-one language and a real closing edge')
if __name__=='__main__':
 z=json.loads(Path(__file__).with_name('graph.json').read_text())
 single(z['single']);double(z['doubled']);fan(z['shared'])
