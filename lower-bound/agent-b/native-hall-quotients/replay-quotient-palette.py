"""Replay an exact projected support language without SAT."""
from itertools import combinations
import json
from pathlib import Path
import sys

src,d,p=(json.loads(Path(f).read_text())for f in sys.argv[1:])
a=src['reader'];n=a['n'];E=set(map(tuple,a['edges']))
Q=set(map(tuple,d['edges']));F=d['folds'];m=d['label_map']
assert n==49 and F==[[11,23],[21,35]]
K={u for z in F for u in z}
def e(u,v):return tuple(sorted((u,v)))
N=[{u for u in range(41)if u not in K and any(e(u,v)in E for v in z)}for z in F]
H=sorted(N[0]&N[1]);assert H==p['common']==[22,24,25,26,27,28,29,30]
R={m[u]for u in H}; P={m[11],m[21]}
assert len(R)==8 and len(P)==2 and not R&P and all(e(u,v)in Q for u in R for v in P) and e(*P)in Q
J=[24,25,30,28,29]
assert {e(u,v)for u,v in combinations(H,2)if e(u,v)not in E}=={e(u,v)for u,v in zip(J,J[1:]+J[:1])}
assert {e(m[u],m[v])for u,v in combinations(H,2)if e(u,v)not in E}=={e(u,v)for u,v in combinations(R,2)if e(u,v)not in Q}
def patterns(w=()):
 if len(w)==8:
  yield w; return
 for c in range(2+max(w,default=-1)):
  if all(w[i]!=c or e(H[i],H[len(w)])not in E for i in range(len(w))):
   yield from patterns((*w,c))
G={tuple(x['pattern']):x['word']for x in p['profiles']}
assert len(G)==len(p['profiles'])==11 and set(G)==set(patterns())
assert sorted(len(set(w))for w in G)==[6]*5+[7]*5+[8]
for w,s in G.items():
 assert len(s)==n and [s[u]for u in H]==list(w) and all(s[u]!=s[v]for u,v in E)
 assert s[11]==s[23]
 if len(set(w))<8:assert s[21]==s[35]
# The second fold forces 21=35 to the unique absent hue in a rainbow H,
# and vertex 11 alone already sees all of H and is adjacent to 21.
assert all(e(11,u)in E for u in H) and (11,21)in E
for z in combinations(sorted(R),2):
 if z not in Q:assert any(all(e in Q|{z}for e in combinations(k,2))for k in combinations(sorted(R|P),8))
w0,w1=d['joint_words'];A=[set(s)for s in p['anchors']]
assert len(A[0]|A[1])==10 and all(U<=V for U,V in zip(A,N))
assert all(w0[u]==w1[u] for u in A[0]|A[1])
for i,s in enumerate((w0,w1)):
 assert all(s[u]!=s[v]for u,v in E) and s[F[i][0]]==s[F[i][1]]
 assert len(A[i])==8 and {s[u]for u in A[i]}==set(range(1,9))
print('11 patterns: original/first fold admit 11, second/both admit 10. Rainbow excluded by one fold; 10-anchor finer word needs both.')
