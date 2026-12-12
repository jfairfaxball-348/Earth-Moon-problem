"""Independent standard-library geometry, boundary masks, and the induced face-budget closure."""
from itertools import combinations
from pathlib import Path
import json
from rank_and_rotation import chart,edge,sulanke
from colorproof import decision
def es(x):return set(map(tuple,x))
def proper(n,E,w,k):return len(w)==n and all(0<=c<k for c in w) and all(w[u]!=w[v]for u,v in E)
def main():
 D=json.loads(Path(__file__).with_name('graphs.json').read_text());L=D['left'];R=D['right'];C=D['cap']
 FE=chart(L);GE=chart(R);HE=chart(C)
 x=R['root'];p,q=R['heads'];names=set(R['names']);K=set(R['kernel'])
 A={e for e in GE if set(e)<=K}|{edge(x,s)for s in names}
 assert len(K)==13 and len(A)==68 and {x,*names}<=K
 assert all(edge(s,t)in GE for s in names for t in (p,q))
 assert decision(18,A,9,next(c for c in combinations(sorted(K),9)if set(combinations(c,2))<=A))[0]is None
 V=set(L['covers'][1]);assert len(V)==11 and not V&set(range(4))
 l=es(f for f in FE if set(f)<=V|{0,1});J={u:i for i,u in enumerate(sorted(V))}
 sulanke({edge(J[u],J[v])for u,v in l if {u,v}<=V})
 assert all(edge(0,u)in l or edge(1,u)in l for u in V)
 assert len({edge(0 if u==1 else u,0 if v==1 else v)for u,v in l})==61
 path={(0,2),(0,3),(1,3)};gaps={(0,1),(1,2),(2,3)}
 U=set(range(12))-set(C['path']);cyc={u for u in U if sum(edge(u,v)in HE for v in U-{u})==5};Q=U-cyc
 assert len(cyc)==5 and len(Q)==3
 assert all(edge(u,v)in HE for u in Q for v in (U|set(C['path']))-{u})
 assert all(sum(edge(u,v)in HE for v in cyc-{u})==2 for u in cyc)
 r0={min(cyc)}
 for _ in range(4):r0|={u for u in cyc if any(edge(u,v)in HE for v in r0-{u})}
 assert r0==cyc and all(edge(u,v)in HE for u in U for v in C['path'])
 for c in D['charts']:
  F=chart(c);n=c['n'];assert n==29 and len(F)==147 and list(c['ports'])==[0,1,2,3]
  A0={int(k):v for k,v in c['projection_left'].items()};B={int(k):v for k,v in c['projection_right'].items()}
  assert set(A0)==V|{0,1} and len(set(A0.values()))==13 and [A0[0],A0[1]]==[0,1]
  assert len(set(B.values()))==18 and set(B)==set(range(18))
  w=c['body_w']
  assert set(A0.values())&set(B.values())=={1,w}
  assert B[x]==2 and {B[p],B[q]}=={1,3}
  M={edge(A0[u],A0[v])for u,v in l};N={edge(B[u],B[v])for u,v in GE}
  h=set(combinations(range(4),2))&F;g,=es(c['missing_actual'])
  assert g in {(0,2),(0,3)} and h==path-{g}
  assert M|N|(path-{g})==F
  for z,preserve in ((c['equal_word'],True),(c['distinct_word'],False)):
   assert proper(n,F,z,9) and (z[g[0]]==z[g[1]])==preserve
  T=c['candidate'];t={int(k):v for k,v in T['cap_projection'].items()}
  assert len(set(t.values()))==12 and set(t)==set(range(12)) and [t[u]for u in C['path']]==[0,1,2,3]
  assert set(t.values())&set(range(29))==set(range(4))
  Z={edge(t[u],t[v])for u,v in HE};ET=es(T['edges'])
  assert Z|F==ET and len(ET)==203 and T['n']==37
  assert proper(37,ET,T['word10'],10)
  rr={B[u]for u in K|{p,q}};ll=set(A0.values())
  assert rr&ll=={1,w}
  S=rr|ll|set(t.values());assert S==set(T['induced_scope']) and len(S)==34
  restricted={e for e in ET if set(e)<=S}
  assert len(restricted)==191 and len(S-set(t.values()))==22
  # There are no cross-donor interior edges except passage through the one true hinge.
  i=ll-{0,1,w};j=rr-{1,2,3,w}
  assert not any(edge(u,v)in restricted for u in i for v in j)
  assert 191>(3*34-6)+(3*34-10) 
  # Closing the bare cap by additionally sharing w duplicates at most four spokes.
  assert 191-4>6*33-12
  print('29/147 native layers and 2 exact masks:',g,'; abstract 37/203 exact ten; old cap excluded on 34/191')
if __name__=='__main__':main()
