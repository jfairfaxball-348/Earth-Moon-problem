"""Build and replay a cap with native conditional veto for every original gap."""
from itertools import combinations
from pathlib import Path
import argparse,json,networkx as nx
R=Path(__file__).resolve().parent;C=R.parent/'2026-12-15-critical-ternary-carriers'
def load(p):return json.loads(p.read_text())
def es(q):return set(map(tuple,q))
def e(a,b):return tuple(sorted((a,b)))
def rot(n,P):
 G=nx.Graph(sorted(P));G.add_nodes_from(range(n));ok,H=nx.check_planarity(G);assert ok;H.check_structure()
 return [list(H.neighbors_cw_order(v))for v in range(n)]
def proper(w,n,E):
 return len(w)==n and all(0<=x<9 for x in w)and all(w[u]!=w[v]for u,v in E)
D=load(R/'native-eight-cut-positive-cap.json');E0=es(D['edges']);cuts=list(map(tuple,D['missing']))
apex=D['apex'];F=es(load(C/'critical-donor-17.json')['edges']);assert E0==(F-set(cuts))|{(v,apex)for v in range(17)}
atlas={tuple(p):w+[8]for p,w in load(C/'donor82-deletions.json')if tuple(p)in set(cuts)}
assert set(atlas)==set(cuts)
U=[load(R/f'B2340-quiet-wing-equality-{i}.json')for i in [0,2]]
for S in U:
 n=S['n'];E=es(S['edges']);P=list(map(es,S['pages']));r,b=S['forced_if_equal'];g,h=S['guard_pair']
 assert n==13 and P[0]|P[1]==E and not P[0]&P[1] and len(E)==60
 assert b==S['quiet']and all(b not in p for p in P[1])
 assert e(r,b)not in E and e(g,h)not in E
 old=set(range(n))-{g,h}
 assert {u for u,v in E if v in (g,h)}==old
 assert g==11 and h==12 and old==set(range(11))
 J={q for q in E if set(q)<=old}|{e(r,b)}
 F1=set(combinations(range(11),2))-J;V={v for q in F1 for v in q}
 assert len(F1)==len(V)==5 and all(sum(v in q for q in F1)==2 for v in V)
 # Adding back the cut recreates K6 join C5, a nine-chromatic
 # graph. The guard pair covers all 11 sites, so overlapping
 # guard hues forces the cut equality at ambient nine.
 assert set(S['modes'])=={'active-equal','inactive-equal','inactive-different'}
 for tag,w in S['modes'].items():
  assert proper(w,13,E)
  assert (w[g]==w[h])==tag.startswith('active')
  assert (w[r]==w[b])==tag.endswith('-equal')
 for j,p in enumerate(P):
  A=nx.PlanarEmbedding();A.set_data(dict(enumerate(S['rot'][j])));A.check_structure()
  assert {e(a,b)for a,b in A.edges}==p
def build(gaps):
 P=list(map(es,D['pages']));W=[];L=[];n=D['n']
 for i,(u,v) in enumerate(gaps):
  M=[];q=[]
  for j,r in enumerate((u,v)):
   S=U[j];a,b=S['forced_if_equal'];I={v:(r if v==a else -1)for v in range(13)}
   for v in sorted(I):
    if v==a:continue
    I[v]=n;n+=1
   for t,p in enumerate(S['pages']):P[t]|={e(I[u],I[v])for u,v in p}
   M.append(I);q.append(I[b])
  W.append(M);L.append(e(*q))
 before=P[0]|P[1]
 assert all(not set(q)&set(r)for q in L for r in P[1])
 P[1]|=set(L);E=P[0]|P[1]
 assert not P[0]&P[1]
 assert max(map(len,nx.find_cliques(nx.Graph(sorted(E)))))==7
 R0=[rot(n,p)for p in P]
 return n,E,P,R0,W,L,before
def complete(w,gaps,data,off,special=None):
 n,E,P,rotations,M,L,before=data
 z=w+[-1]*(n-18)
 for i,(u,v) in enumerate(gaps):
  for j,root in enumerate((u,v)):
   F=U[j];a,b=F['forced_if_equal'];m=M[i][j]
   mode=('active-equal'if (i,j)not in off else'inactive-different'if (i,j)==special else'inactive-equal')
   W=F['modes'][mode];p=W[a];q=w[root]
   for u,c in enumerate(W):
    t=q if c==p else p if c==q else c
    assert z[m[u]]in (-1,t);z[m[u]]=t
   g,h=F['guard_pair'];assert (z[m[g]]!=z[m[h]])==((i,j)in off)
 return z
a=(1,12)
small=build([a]);s=complete(atlas[a],[a],small,set());assert proper(s,42,small[-1])and s[small[-2][0][0]]==s[small[-2][0][1]]
for q,w in atlas.items():
 if q!=a:assert proper(complete(w,[a],small,set()),42,small[1])
print('42/212 [107+105]: native conditional veto of one previously live singleton')
full=build(cuts)
for i,q in enumerate(cuts):
 for j in range(2):
  w=complete(atlas[q],cuts,full,{(i,j)},(i,j));assert proper(w,full[0],full[1])
print(full[0],len(full[1]),list(map(len,full[2])),'all but the all-active flag word extend by explicit templates')
# With all flags active, every compared pair of outputs transfers its
# gap's endpoints. The real comparison makes every original cut different,
# contradicting the old positive cap under nine. For any nonempty set of
# inactive flags choose one (i,j) for the 'different' template and make i
# the cap's only monochromatic gap. All other output pairs use their roots.
for file,info in [('native-42-quiet-veto-control.json',small),('native-210-quiet-veto-network.json',full)]:
 f=R/file
 if f.exists():
  data=load(f);n,E,P,*_=info
  assert data['n']==n and es(data['edges'])==E and list(map(es,data['pages']))==P
  assert proper(data['word9'],n,E)
  for i,p in enumerate(P):
   B=nx.PlanarEmbedding();B.set_data(dict(enumerate(data['rot'][i])));B.check_structure()
   assert {e(u,v)for u,v in B.edges}==p
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--emit',type=Path);args=p.parse_args()
 if args.emit:
  w=complete(atlas[cuts[0]],cuts,full,{(0,0)},(0,0))
  n,E,P,R0,_,_,_=full
  args.emit.write_text(json.dumps(dict(n=n,edges=sorted(E),pages=list(map(sorted,P)),rot=R0,word9=w,status='CONTROL'),separators=(',',':'))+chr(10))
