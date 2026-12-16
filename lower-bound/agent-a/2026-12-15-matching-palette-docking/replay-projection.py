"""No SAT dependency. Pass four-folds.json and replay-four-folds.py from A #1406."""
from itertools import combinations
import json
from pathlib import Path
import runpy
import sys

D=json.loads(Path(sys.argv[1]).read_text())
lib=runpy.run_path(sys.argv[2]); check,clique8=lib['check'],lib['clique8']
z=json.loads(Path(__file__).with_name('projection.json').read_text())
b,g=D['B'],D['new']; E,Q=check(b); A,P=check(g); C,T=check(z)
h=[11,21,22,25,26,34,35,36]; f=g['pairs']; m=g['map']
assert f==[[23,30],[27,32]] and z['anchors']==[m[i]for i in h]
def e(a,b):return tuple(sorted((a,b)))
cross={e(a,b)for a in [11,22,25,26] for b in [34,35,36]}
assert {p for p in combinations(h,2)if p not in E}==cross
assert e(m[23],m[27])in A
assert all(e(m[u],m[v])in A for u in (23,27) for v in h)
def patterns(H,A,w=()):
 if len(w)==len(H):
    yield w;return
 for c in range(2+max(w,default=-1)):
    if all(c!=k or e(H[i],H[len(w)])not in A for i,k in enumerate(w)):
        yield from patterns(H,A,(*w,c))
profiles={tuple(r['pattern']):r for r in z['projection']}
assert len(z['projection'])==len(profiles)==73 and set(profiles)==set(patterns(h,E))
rainbow=tuple(range(8))
assert [w for w,r in profiles.items() if r['result']!=1]==[rainbow]
def word(w,p,folds):
 assert len(w)==47 and all(0<=v<9 for v in w)
 assert tuple(w[i]for i in h)==p and all(w[u]!=w[v]for u,v in E)
 assert all(w[u]==w[v]for u,v in folds)
for p,r in profiles.items():
 if p!=rainbow:word(r['word'],p,f)
for s,p in zip(z['single_rainbows'],f):word(s,rainbow,[p])
# The two adjacent merged sites would both require the unique ninth hue.
assert profiles[rainbow]['word'] is None

surv=set(profiles)-{rainbow}; K=z['anchors']; counts=[]
for step in z['steps']:
 p=step['page']; edge=tuple(step['e'])
 assert edge not in P[0]|P[1] and edge in {e(m[u],m[v])for u,v in cross}
 for q in step['moves']:
    q=tuple(q); j=int(q in P[1]);P[j].remove(q);P[1-j].add(q)
 P[p].add(edge)
 i,j=map(K.index,edge);surv={r for r in surv if r[i]!=r[j]};counts.append(len(surv))
assert P==T and len(C)==236 and list(map(len,T))==[116,120] and not clique8(45,C)
for r in surv:
 w=profiles[r]['word']
 assert all(w[m.index(a)]!=w[m.index(b)]for a,b in C)
assert counts==[59,46,36,31]

old=[m[b['label_map'][i]]for i in [22,24,25,26,27,28,29,30]]
V={tuple(r['pattern']):r['word']for r in z['old_projection']}
assert len(set(old))==8 and len(V)==10 and set(V)==set(patterns(old,A))-{rainbow}
for p,w in V.items():
 assert len(w)==45 and all(0<=v<9 for v in w) and tuple(w[i]for i in old)==p
 assert all(w[a]!=w[b]for a,b in A)
print('New interface: 73 base, 73 each single fold, 72 both; four drawn cross-links retain exactly 31. Old interface at both folds: still all ten nonrainbow patterns.')
