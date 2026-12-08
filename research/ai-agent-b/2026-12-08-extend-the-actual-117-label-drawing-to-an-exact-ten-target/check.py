"""Check exact chromatic architecture and all induced Euler bounds with a tree DP."""
from pathlib import Path
import argparse,itertools as it,json,math,sys,time
def bank(t):
 assert t==4
 return json.loads(Path(__file__).with_name('bank.json').read_text())
def e(u,v):return tuple(sorted((u,v)))
def es(U):return {e(*f)for f in U}
def K(U):return es(it.combinations(U,2))
def pent(A,R):return K(A)|es(it.product(A,R))|es(zip(R,R[1:]+R[:1]))
def extend_check(start,steps,raw):
 E=es(start);V=set(it.chain.from_iterable(start));T=[set(V)];P=[-1];loc={f:0 for f in E}
 for row in steps:
  cut=e(*row['old']);U=row['new'];A=row['left'];B=row['right'];assert cut in E and not V&set(U) and set(A)|set(B)==set(U) and not set(A)&set(B)
  W=set(cut)|set(U);P.append(loc[cut]);T.append(W)
  E.remove(cut)
  if len(U)in (7,8):body=K(U)
  else:assert len(U)in (9,10);body=pent(U[:-5],U[-5:])
  F=body|es(it.product(cut[:1],A))|es(it.product(cut[1:],B))
  assert not E&F
  E|=F;V|=set(U)
  for f in F:loc[f]=len(T)-1
 assert E==raw
 return T,P
def word(n,E,C,k):
 assert len(C)==n and all(v in range(k)for v in C) and all(C[u]!=C[v]for u,v in E)
def prove(Z):
 n=Z['n'];E=es(Z['edges']);old=Z['old'];O=es(old['edges']);p,x=47,48;R=set(old.get('two_reserves',[49,57]))
 word(n,E,Z['ten'],10);word(59,O,old['nine'],9)
 assert e(p,x)in O and e(*R)in O and not ({e(x,u)for u in R}&E)
 # Actual bank: K5 join pentagon, followed by four split K8 receivers
 # and one split K5 join pentagon receiver. Restoring each cut in any
 # seven-word would obtain its rank-eight input; the split end transfers
 # the inequality backwards. Pole 47 makes this rank-nine.
 b=bank(4);B=es(b['edges']);assert O&K(range(48))==B|es(it.product([p],range(47)))
 seq=[dict(old=q['deleted'],new=q['vertices'],left=q['attach_left'],right=q['attach_right'])for q in b['steps']]
 T,P=extend_check(pent(list(range(5)),list(range(5,10))),seq,B)
 # Original rank-nine donor K6 join pentagon and its exact two-fan coverage.
 J=set(old['gates'][0]['D']);F=O&K(sorted(J));A=sorted(u for u in J if sum(u in f for f in F)==10)
 H=J-set(A);assert len(A)==6 and len(H)==5
 walks=[(min(H),u)for u in sorted(H)if e(min(H),u)in F]
 s=walks[0][0];a=walks[0][1];R0=[s,a]
 while len(R0)<5:
  R0.append(next(j for j in H-set(R0)if e(R0[-1],j)in F))
 assert F==pent(A,R0)
 h0=R
 assert h0=={u for u in J if e(x,u)not in O}
 oldfan={v for v in range(47)if es(it.product([v],h0))<=O};direct={v for v in range(47)if e(x,v)in O}
 fans=set(Z['new_fan_targets']);generic=set(Z['new_direct_targets']);assert set(range(47))==oldfan|direct|fans|generic
 assert not (fans|generic)&(oldfan|direct) and not fans&generic
 F0=O|es(it.product([x],generic));w0=Z['common_private_reserve'];P0={p,x}|R
 if w0 is not None:P0.add(w0)
 T.append(J|{x});P.append(0)
 for k,row in enumerate(Z['bodies']):
  oldR=row['shared'];w=row['reserve'];D=row['body'];M=row['map'];U=set(M);W=es(D['edges'])
  rank9=Z.get('independent_rank_nine_bodies',False);word(D['n'],W,D['nine' if rank9 else 'eight'],9 if rank9 else 8)
  pshared=Z.get('shared_bank_pole_inside_body',False)
  assert U&set(range(59))==({oldR,p}if pshared else {oldR}) and len(U)==D['n'] and oldR in R and w not in R
  if k:
   assert U&U0==(({w0}if w0 is not None else set())|({p}if pshared else set()))
  U0=U
  W0=es((M[u],M[v])for u,v in W)
  F0|=W0|es(it.product([x],U-{oldR,w}))|es(it.product([w],fans))
  if not rank9:F0|=es(it.product([p],U))
  q=6 if rank9 else 5
  B1,J1=extend_check(pent(list(range(q)),list(range(q,q+5))),D['steps'],W)
  off=len(T)
  # A separate reserve, if any, is kept in all bags to connect the fan.
  P0.add(w)
  T.extend({M[v]for v in B0}for B0 in B1);P.extend(0 if i<0 else i+off for i in J1)
 assert F0==E
 # If old live target u=x, both actual w's lose x's hue. At least one
 # old reserve is distinct from x because 49--57 is an actual edge.
 # Its selected rank-nine branch (body + pole) has no vertex of hue x.
 return [V|P0 for V in T],P
def hereditary(T,P,E):
 k=len(T);assert P[0]==-1 and all(0<=P[j]<j for j in range(1,k))
 Kids=[[]for _ in T];owned=[set()for _ in T];present=set()
 for j,V in enumerate(T):
  sep=V&T[P[j]]if P[j]>=0 else set();assert V&present==sep
  present|=V
  if j:Kids[P[j]].append(j)
 edge_rem=E.copy()
 for j,V in enumerate(T):
  owned[j]=K(sorted(V))&edge_rem;edge_rem-=owned[j]
 assert not edge_rem
 tab=[None]*k;low=-10**9
 for b in reversed(range(k)):
  V=sorted(T[b]);idx={u:i for i,u in enumerate(V)};p=sorted(T[b]&T[P[b]])if b else [];ptr=[idx[u]for u in p]
  kidmaps=[(j,[idx[u]for u in sorted(T[j]&T[b])])for j in Kids[b]]
  def proj(M,A):return sum(((M>>j)&1)<<q for q,j in enumerate(A))
  fresh=sum(1<<i for i,u in enumerate(V)if u not in p)
  W=[0]*len(V)
  for u,v in owned[b]:W[idx[v]]|=1<<idx[u];W[idx[u]]|=1<<idx[v]
  val=[0]*(1<<len(V));out=[[low]*4 for _ in range(1<<len(p))]
  for m in range(1<<len(V)):
   if m:
    b0=m&-m;i=b0.bit_length()-1;S=m^b0;val[m]=val[S]+(W[i]&S).bit_count()
   f=(fresh&m).bit_count();A=[low]*4;A[min(3,f)]=val[m]-6*f
   for j,J in kidmaps:
    B=tab[j][proj(m,J)];C=[low]*4
    for u in range(4):
     if A[u]<=low:continue
     for v in range(4):
      if B[v]>low:
       w=min(3,u+v);C[w]=max(C[w],A[u]+B[v])
    A=C
   C=out[proj(m,ptr)]
   for u in range(4):C[u]=max(C[u],A[u])
  tab[b]=out
 target=tab[0][0]
 def back(b,want,index):
  V=sorted(T[b]);idx={u:i for i,u in enumerate(V)};p=sorted(T[b]&T[P[b]])if b else []
  base={v for i,v in enumerate(p)if want>>i&1};child=Kids[b];local=[v for v in V if v not in p]
  for mask in range(1<<len(local)):
   Z=base|{v for i,v in enumerate(local)if mask>>i&1}
   score=len(owned[b]&K(sorted(Z)))-6*mask.bit_count()
   init=min(3,mask.bit_count());choices={}
   M0={init:(score,[])}
   for j in child:
    A=sorted(T[b]&T[j]);m=sum(1<<i for i,v in enumerate(A)if v in Z)
    M1={}
    for u,(a,vs)in M0.items():
     for v,c in enumerate(tab[j][m]):
      s=min(3,u+v)
      if c>low and (s not in M1 or a+c>M1[s][0]):M1[s]=(a+c,vs+[(j,m,v)])
    M0=M1
   if index in M0 and M0[index][0]==tab[b][want][index]:
    out=Z.copy()
    for j,m,v in M0[index][1]:out|=back(j,m,v)
    return out
  raise AssertionError((b,want,index))
 U=back(0,0,3);assert len(U)>=3 and len(E&K(sorted(U)))-6*len(U)==target[3]
 return target,sorted(U)
def component(V,E,x):
 N={u:set()for u in V}
 for u,v in E:
  assert u in N and v in N
  N[u].add(v);N[v].add(u)
 S={x};Q=[x]
 while Q:
  for y in N[Q.pop()]-S:S.add(y);Q.append(y)
 return S

def rotation(n,E,R):
 assert len(R)==n
 D={(i,j)for i,W in enumerate(R)for j in W}
 assert len(D)==2*len(E) and es(D)==E
 assert all(0<=i<n and 0<=j<n and i!=j and (j,i) in D for i,j in D)
 assert len(D)==sum(map(len,R))
 F=sum(not W for W in R)
 while D:
  u,v=start=min(D)
  while (u,v)in D:
   D.remove((u,v));C=R[v];u,v=v,C[(C.index(u)+1)%len(C)]
  assert (u,v)==start;F+=1
 U=set(range(n));c=0
 while U:
  U-=component(range(n),E,min(U));c+=1
 assert n-len(E)+F==2*c


def main():
 f=Path(__file__).with_name('actual-target-306-1796.json');z=json.loads(f.read_text());B,P=prove(z)
 E=es(z['edges']);assert (z['n'],len(E))==(306,1796)
 H,V=hereditary(B,P,E);assert H==z['inherited_euler']==[0,-6,-11,-13]
 W=list(map(es,z['native_prefix_pages']));n=z['native_prefix_n']
 assert n==117 and sum(map(len,W))==618 and not W[0]&W[1]
 for E0,R in zip(W,z['native_prefix_rotations'],strict=True):rotation(n,E0,R)
 F=E&K(range(n));assert F==(W[0]|W[1])|es((48,u)for u in z['new_direct_targets'])
 print('Exact ten on 306/1796, induced Euler score -13, original-label native 117/618 prefix checked')

if __name__=='__main__':main()
