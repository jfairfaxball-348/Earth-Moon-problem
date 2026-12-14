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

def mask(w,flags):
 return sum(1<<i for i,(u,v) in enumerate(flags) if w[u]==w[v])
def check(d):
 S0,S1=map(set,d['supports'])
 K0={int(v):c for v,c in d['graft_word'].items()}
 L=set(K0);assert len(L)==25 and L&set(range(18))=={13,15} and len(set(range(18))|L)==41
 R={tuple(e)for e in d['graft_edges']};F0={tuple(e)for e in d['old_source']}
 assert R<=F0 and all(K(S)&R for S in I.combinations(L,4))
 assert all(K0[u]!=K0[v]for u,v in R)
 assert K0[13]==2 and K0[15]==5 and S1-L=={7}
 assert {K0[u]for u in S0}==set(range(9))-{7}
 assert {K0[u]for u in S1&L}==set(range(9))-{3,7}
 assert {e(v,u)for v in [7,14]for u in [13,15]}|{(7,14)}<=F0
 flags=d['omitted'];assert {mask(w,flags)for w in d['old_words']}==set(range(1,16))
 for g in d['charts']:
  F,P=draw(g);n=g['n'];assert n==43 and len(F)in (236,237) and R<=F
  H={e for e in F if e[1]<41};left={e for e in H if e[1]<18}
  cut={tuple(e)for e in g['remaining_cut']}
  assert cut in ({(4,14),(9,14)},{(4,14)}) and {(7,13),(7,15),(7,14),(13,14),(14,15)}<=H
  assert H==F0-cut and F==H|join(S0,[41])|join(S1|{14},[42])|{(41,42)}
  assert F0=={q for q in F0 if q[1]<18}|R # no hidden cross-body edge on the donor slice
  z=g['zero_word'];proper(F,43,z,9);assert mask(z,flags)==0
  for w in d['old_words']:
   proper(left,18,w,9);A=set(range(9))-{w[13],w[15]};assert len(A)==7
   assert len({w[7],w[14]})==2 and {w[7],w[14]}<=A
   good=bad=0;accepted=False
   for t in I.permutations(sorted(A)):
    pi={2:w[13],5:w[15],**dict(zip([0,1,3,4,6,7,8],t))}
    ok=pi[3] not in (w[7],w[14])
    if ok:
     good+=1
     if not accepted:
      full=w+[pi[K0[v]]for v in range(18,41)]+[pi[7],pi[3]]
      proper(F,43,full,9);accepted=True
    else:bad+=1
   assert (bad,good)==(1440,3600)
  print('native exact-nine with two alignment bans:',n,len(F),list(map(len,P)),'zero flag also checked')
if __name__=='__main__':
 check(json.loads(Path(__file__).with_name('graph.json').read_text()))
