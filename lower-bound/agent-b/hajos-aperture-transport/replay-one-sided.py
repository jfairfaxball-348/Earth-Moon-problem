"""Replay A's one-sided fresh hue step using literal edge assignments."""
import json,sys
import networkx as nx
D,F=[json.load(open(p))for p in sys.argv[1:3]]
def chk(d,c):
 n=d['n'];e=set(map(tuple,d['edges']));p=[set(map(tuple,q))for q in d['pages']]
 assert n==38 and list(map(len,p))==c and p[0]|p[1]==e and not p[0]&p[1]
 for q,R in zip(p,d['rot']):
  b=nx.PlanarEmbedding();b.set_data(dict(enumerate(R)));b.check_structure()
  assert {tuple(sorted(f))for f in b.edges}==q
 proper(d['word9'],e)
 return e,p
def proper(w,e):
 assert len(w)==38 and set(w)<=set(range(9)) and all(w[u]!=w[v]for u,v in e)
A,Q=chk(D,[99,97]);B,R=chk(F,[100,97])
assert B==A|{(7,33)} and A<B
assert R[0]==Q[0]|{(31,32)} and R[1]==(Q[1]-{(31,32)})|{(7,33)}
assert set(F['live_modes'])=={'0,3','3,4'}
for mode,w in F['live_modes'].items():
 proper(w,B)
 assert [w[v]for v in (7,0,8,5,33)]==[0,1,2,*map(int,mode.split(','))]
 assert w[37] not in {w[u] for u in (0,5,7,8,33)}
k=[(min(33,v),max(33,v))for v in [0,7,8]]
assert all(e in B for e in k)
# Right output is adjacent to all three seam names; hence
# the previous (left-fresh,right-hinge) mode cannot extend.
print('38/197 [100+97], both remaining fresh-hue modes lift, right hinge mode excluded.')
