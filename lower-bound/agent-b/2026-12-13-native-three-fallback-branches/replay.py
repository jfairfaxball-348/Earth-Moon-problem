"""Verify all three actual branches of the native mixed-fallback tree."""
import json
from gzip import decompress
from base64 import b85decode
from pathlib import Path
from rotcheck import e,planar_rotation
from cellcheck import check
from hostcheck import replay as hostcheck,local_language
P=Path(__file__).resolve().parent
def obj(d):return set(map(tuple,d['edges']))
def local_word(d,M,w):
 v=w[:];X,Y,G,H=[M[k]for k in (0,1,9,10)];used={v[G],v[H]};p0=v[X];p1=v[Y]
 assert len(used)==2 and p0 not in used and p1 not in used
 if p0==p1:
  f=[c for c in range(9)if c not in used|{p0}];F=[f[0],f[0],*f[1:]]
  assert len(F)==7
  for q,c in zip(range(2,9),F):v[M[q]]=c
 else:
  E=obj(d)
  a=next(u for u in range(2,9)if (1,u)in E)
  b=next(u for u in range(2,9)if (0,u)in E)
  assert a!=b
  v[M[a]]=p0;v[M[b]]=p1
  for q,c in zip((u for u in range(2,9)if u not in (a,b)),(i for i in range(9)if i not in used|{p0,p1})):v[M[q]]=c
 assert all(v[M[a]]!=v[M[b]] for a,b in obj(d))
 return v
def run(root,s):
 hostcheck(root);base=s['parent'];assert obj(base['source'])==obj(root)
 m={int(u):v for u,v in root['map'].items()};I=tuple(m[u]for u in root['local']['input']);old=obj(root)
 pairs=[tuple(m[u]for u in p)for p in [root['local']['output'],*root['local']['missing']]]
 assert [list(p)for p in pairs]==s['all_input_pairs']
 stages=[(base['branch'],base['child'],base['child_map'])]+[(d['branch'],d['local'],d['map'])for d in s['append']]
 assert sorted(i for i,_,_ in stages)==[0,1,2]
 n=s['n'];w=list(root['equal_input_word'])+[-1]*(n-root['n']);assert w[I[0]]==w[I[1]]
 for j,d,mapping in stages:
  check(d);M={int(a):b for a,b in mapping.items()};prior=set().union(*old)
  assert len(M)==len(set(M.values()))==11
  assert tuple(M[u]for u in d['input'])==pairs[j]
  assert set(M.values())&prior=={M[u]for u in d['ports']}
  E={e(M[u],M[v])for u,v in obj(d)}
  assert len(E&old)==5
  w=local_word(d,M,w);old|=E
 assert n==57 and len(old)==297 and old==obj(s)
 Q=[{tuple(f)for f in p}for p in s['pages']]
 assert not Q[0]&Q[1]and set.union(*Q)==old
 for p,r in zip(Q,s['rot']):planar_rotation(n,p,r)
 assert set(w)==set(range(9))and all(w[u]!=w[v]for u,v in old)
 # If the root inlet is equal, the first cell's local proof forces at
 # least one of the chosen pairs to match. That same *actual* pair is
 # an inlet of the corresponding checked child. The 3-way consequence
 # follows by applying the child's literal fallback proof.
 print('Verified native 57/297 with all three actual fallback branches; ordinary nine incl. equal root inlet')
if __name__=='__main__':
 root,s=json.loads(decompress(b85decode(''.join((P/'chart.b85').read_text().split()))));run(root,s)
