"""Independent colour-language and Hall-recolouring checks on actual native proxy assemblies."""
from itertools import product,combinations
from pathlib import Path
from base64 import b85decode
from gzip import decompress
import json
from controls import geom,word
from rotation import edge,edges
P=Path(__file__).resolve().parent
def load(s):
 return json.loads(decompress(b85decode(''.join((P/s).read_text().split()))))
def compact(E):
 K=set(combinations(range(11),2));F=K-E;U=set(u for e in F for u in e)
 assert E<=K and len(F)==len(U)==5 and all(sum(u in e for e in F)==2 for u in U)
def donor():
 d=json.loads((P/'donor.json').read_text());E=edges(d['base_pages'][0],11)|edges(d['base_pages'][1],11)
 compact(E);V=set(range(11))
 for S in d['steps']:
  n=S['local_order'];B=edges(S['local_pages'][0],n)|edges(S['local_pages'][1],n)
  u,v=S['local_gap'];b=edge(u,v);c=tuple(S['old_edge'])
  assert c in E and b not in B
  if n==9:assert B|{b}==set(combinations(range(9),2))
  else:assert n==11;compact(B|{b})
  P0=dict(S['new_map']);assert len(P0)==len(set(P0.values()))==n and set(P0)==set(range(n))
  r,=set(P0.values())&V;assert r in c and r in (P0[u],P0[v])
  x,=set(c)-{r};y,={P0[u],P0[v]}-{r};assert edge(x,y)==tuple(S['bridge'])
  E=(E-{c})|{edge(P0[u],P0[v])for u,v in B}|{edge(x,y)};V.update(P0.values())
 assert E==edges(d['edges_part1'],29)|edges(d['edges_part2'],29) and len(E)==134 and len(V)==29
 return E
def local(a,E):
 x,z=a['proxy'],a['apex'];N=a['n'];S=set(a['proxy_sites']);L=set(a['old_apex_neighbours'])
 assert (x,z,N)==(29,30,31) and S and S<=set(range(29)) and L<=set(range(29))
 assert all(not set(e)<=S for e in E)
 assert geom(a['source'])==E
 U={u if v in S else v for u,v in E if u in S or v in S}
 G=geom(a)
 assert G==E|{(u,x)for u in U}|{(u,z)for u in L}|{(x,z)}
 word(a,G,9)
 return G
def base(d,E):
 a,b=d['sources'];G=local(a,E);H=local(b,E);M=dict(d['second_map'])
 p,z=d['shared_edge']
 assert (p,z)==(29,30) and d['n']==60 and set(M)==set(range(31))and len(set(M.values()))==31
 assert (M[29],M[30])==(p,z) and set(M[u]for u in range(29))==set(range(31,60))
 W=G|{edge(M[u],M[v])for u,v in H};X=edges(d['extra'],60);assert not X&W
 assert all(u<29 and v in M.values() for u,v in X)
 Y=edges(d.get('real_additions',[]),60)
 assert all(len(set(e)&{p,z})==1 and set(e)-{p,z}<=set(range(29))|{M[v]for v in range(29)} for e in Y)
 assert not (W|X)&Y
 F=geom(d);assert F==W|X|Y
 word(d,F,9)
 return F,M
def missing(D,F,P0,z):
 N=[{v if u==p else u for u,v in F if p in (u,v)}for p in P0]
 Z={v if u==z else u for u,v in F if z in (u,v)}
 def has_matching(R):
  if any(not V for V in R):return False
  return any(len(set(w))==len(R)for w in product(*R))
 return [sorted(v for v,L in A.items()if v not in Z and has_matching([L-W for W in N]))for A in D]
def hall(d,E):
 g=d['source'];F,M=base(g,E)
 X=geom(d);p,z,q=d['proxy_triangle'];assert (p,z,q)==(29,30,60)
 assert d['n']==61 and all(edge(a,b)in X for a,b in combinations((p,z,q),2))
 assert X==F|{edge(x,q)for x in d['additional_neighbours']}
 word(d,X,9)
 D=[{v:{u if u!=v else w for u,w in E if v in (u,w)}for v in range(29)},
    {M[v]:{M[u if u!=v else w]for u,w in E if v in (u,w)}for v in range(29)}]
 Q=missing(D,X,(p,q),z)
 assert Q==[d['left_uncovered'],d['right_uncovered']]
 print('Native Hall triangle',d['n'],len(X),'uncovered old sites',list(map(len,Q)))
def triple(d,E):
 g=d['source'];F,M0=base(g,E);s=d['third_source'];B=local(s,E)
 p,z=d['shared_edge'];L=dict(d['third_map']);N=d['n']
 assert g['shared_edge']==[p,z] and (L[29],L[30])==(p,z)
 assert set(L)==set(range(31)) and len(set(L.values()))==31
 assert set(L.values())&set(range(60))=={p,z} and N==89
 G=F|{edge(L[u],L[v])for u,v in B};U=edges(d['extra_cross'],N)
 assert len(U)==2 and not U&G and all(v in {L[j]for j in range(29)}for u,v in U)
 assert sum(u<29 for u,v in U)==1 and sum(u in {M0[j]for j in range(29)}for u,v in U)==1
 H=geom(d);assert H==G|U;word(d,H,9)
 print('Native three-body collar with real comparisons on each arm pair',N,len(H))
def align(a,b,X):
 S=[set(range(2,9))for _ in range(7)]
 for u,v in X:
  c,d=a[u],b[v]
  if min(c,d)<2:
   if c==d:return None
  else:S[d-2].discard(c)
 F={}
 def rec(j,P0):
  if j==7:return True
  for v in sorted(S[j]-P0):
   F[j+2]=v
   if rec(j+1,P0|{v}):return True
  return False
 if not rec(0,set()):return None
 return [0,1]+[F[v]for v in range(2,9)]
def language(d,E):
 g=d['source'];F,M=base(g,E);a,b=g['sources'];Mi={v:u for u,v in M.items()}
 D=[local(a,E),local(b,E)];X=[(u,Mi[v])for u,v in g['extra']]
 cases=[]
 for j,s in enumerate((a,b)):
  EE=D[j];P0={(u,v)for u,v in list(E)+[(v,u)for u,v in E]if (u,30)not in EE and (v,29)not in EE}
  A=[tuple(q)for q in d['arcs'][j]]
  assert set(A)==P0 and len(A)==len(P0)
  menus=d['words'][j];assert set(map(int,menus))==set(range(len(A)))
  for t,w in menus.items():
   u,v=A[int(t)]
   for a0 in w:
    assert len(a0)==31 and a0[30]==0 and a0[29]==1
    assert a0[u]==0 and a0[v]==1 and set(a0)==set(range(9))
    assert all(a0[k]!=a0[l]for k,l in EE)
  cases.append((A,menus))
 cnt=0;blocked=0
 for i,(u,v)in enumerate(cases[0][0]):
  for j,(a,b)in enumerate(cases[1][0]):
   if edge(u,M[a])in F or edge(v,M[b])in F:
    blocked+=1;continue
   match=None
   for a0,b0 in product(cases[0][1][str(i)],cases[1][1][str(j)]):
    q=align(a0,b0,X)
    if q is not None:match=(a0,b0,q);break
   assert match is not None
   a0,b0,q=match;w=a0[:]+[q[b0[Mi[u]]]for u in range(31,60)]
   assert len(w)==60 and all(w[u]!=w[v]for u,v in F)
   cnt+=1
 assert cnt==d['declared_joint_count']
 print('Exact active ordered blocking-arc pairs',cnt,'literal impossibilities',blocked)
if __name__=='__main__':
 G=donor()
 for d in load('hall.b85'):hall(d,G)
 for d in load('triple.b85'):triple(d,G)
 for d in load('language.b85'):language(d,G)
