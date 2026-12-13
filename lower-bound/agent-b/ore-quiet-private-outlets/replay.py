"""Stock quiet tile, exact-nine split, and actual paired private outlets."""
from pathlib import Path
from itertools import combinations,product
from base64 import b85decode
from gzip import decompress
import json,sys
P=Path(__file__).resolve().parent
Q=P.parent/'native-proxy-colour-languages'
if not Q.exists():Q=P.parent/'native_proxy_colour_languages_checkpoint'
sys.path.insert(0,str(Q))
import verify as prior
from rotation import edge,edges
from controls import geom,word
def K(A):return set(combinations(sorted(A),2))
def load(name):return json.loads(decompress(b85decode(''.join((P/name).read_text().split()))))
def prove_local(d,E):
 s=d['source'];W=geom(s);word(s,W,9);a,b=d['split'];p,z=29,30
 assert s['n']==31 and s['held']==[z,p] and len(s['quiet'])==2
 S=set(s['source']['proxy_sites']);assert a not in S|set(s['quiet']) and b==31 and E<=W and len(E)==134
 assert all(a not in e for e in E if set(e)&S)
 M=dict(d['tile_map']);assert set(M)==set(range(9)) and M[0]==a and M[1]==b
 assert len(set(M.values()))==9 and set(M.values())&set(range(31))=={a}
 T=[edges(e,9)for e in d['tile_pages']];assert not T[0]&T[1] and set.union(*T)==K(range(9))-{(0,1)}
 j=d['extra_quiet'];assert j==M[2] and all(2 not in e for e in T[0])
 Q=[set(),set()];old=set();U=set(range(29))|set(M.values())
 for i,B in enumerate(s['pages']):
  f=lambda u:b if u==a and i else u
  for u,v in B:
   e=edge(f(u),f(v));Q[i].add(e)
   if (u,v) in E or (v,u) in E:old.add(e)
  R={edge(M[u],M[v])for u,v in T[i]};Q[i]|=R;old|=R
 F=geom(d);word(d,F,9);assert d['n']==39 and len(U)==37
 assert Q==[edges(e,39)for e in d['pages']] and U==set(d['old_rank_labels'])
 assert {e for e in F if set(e)<=U}==old and len(old)==169 and (p,z)in F
 for x,y in old:
  if x in S:assert edge(y,p)in F
  if y in S:assert edge(x,p)in F
 for i,u in enumerate(s['quiet']):assert all(u not in e for e in Q[i])
 assert all(j not in e for e in Q[0])
 # At eight colours the complete cut tile forces a=b; identifying
 # those colours recovers an eight-colouring of the unsplit 29/134.
 print('Native rank-nine body with extra actual quiet outlet',len(U),len(old))
 return F,U,S
def main():
 d=load('assembly.b85');E=prior.donor();F=geom(d);word(d,F,9);n=d['n'];R=set(d['rim'])
 assert R==set(range(2,6))
 L=[prove_local(x,E)for x in d['local_charts']]
 B=[edges(q,6)for q in d['central_pages']]
 assert (B[0]|B[1])==K(range(6)) and set(product(range(2),R))<=B[0]&B[1]
 old=[];outlets=[];elig=[]
 for i,(q,s,j)in enumerate(d['maps']):
  a=d['local_charts'][j];u,v=a['source']['quiet'][::1-2*s];N=dict(q);k=i//4;i0=i%4
  assert len(set(N.values()))==len(N)==39 and set(N)==set(range(39))
  assert (N[30],N[u],N[v])==(k,2+i0,2+((i0-1)%4))
  o=N[a['extra_quiet']];outlets.append(o)
  for h,T in enumerate(a['pages']):B[h^s]|={edge(N[u],N[v])for u,v in T}
  L0,U,S=L[j];A={N[u]for u in U};old.append(A)
  elig.append({N[u]for u in U-S if edge(k,N[u])not in F})
  assert o in elig[-1] and o not in R
 assert len(old)==8 and outlets[:4]==outlets[4:]==d['shared_private_ports'] and len(set(outlets))==4
 assert all((a&b)-R==({outlets[i]}if j==i+4 else set())for (i,a),(j,b)in combinations(list(enumerate(old)),2))
 B[1]-=B[0];assert B==[edges(t,n)for t in d['pages']]
 assert n==290 and K(range(6))<=F
 for i,u,w in d['tight_words']:
  word({'n':n,'word9':w},F,9)
  assert u==outlets[i] and w[u]==w[i//4] and all(w[v]!=w[u]for v in old[i]-{u})
 print('Distinct apex groups with four genuine shared private outlets',n,len(F),'verified sole-use colourings',len(d['tight_words']))
 modes=d['simultaneous_words'];assert set(modes)=={'equal','first','second'}
 Z=set(outlets)
 for k,h,g,t in [('equal',0,0,0),('first',0,1,4),('second',1,1,4)]:
  a=modes[k];w=a['word9'];H=F-{(0,1)} if k=='equal' else F
  word({'n':n,'word9':w},H,9)
  assert w[0]==0 and w[1]==g and all(w[u]==h for u in Z)
  demands=sum(any(w[x]==w[i//4]for x in S-Z)for i,S in enumerate(old))
  assert demands==t==a['other_private_donor_demands']
 print('Sharp private fallback demands: four with held apex edge, zero with equal ends')
if __name__=='__main__':main()
