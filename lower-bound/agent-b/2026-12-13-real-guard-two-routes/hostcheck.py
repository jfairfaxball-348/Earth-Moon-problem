"""Verify a genuine four-label native fallback mount and its conditional modes."""
import json
from gzip import decompress
from base64 import b85decode
from itertools import combinations
from pathlib import Path
from rotcheck import e,planar_rotation
from cellcheck import check
def local_language(d):
 E=set(map(tuple,d['edges']));M=[tuple(e)for e in [d['output'],*d['missing']]]
 I=sorted(set(range(11))-set(d['ports']));V=[-1]*11;V[0]=V[1]=6;V[9]=7;V[10]=8
 O={}
 def search(j):
  if j==len(I):
   k=''.join(str(int(V[u]==V[v]))for u,v in M)
   O[k]=V.copy();return
  v=I[j]
  s={V[u]for u in range(11)if u!=v and V[u]>=0 and e(u,v)in E}
  for c in set(range(9))-s:V[v]=c;search(j+1)
  V[v]=-1
 search(0)
 return O
def replay(d):
 n=d['n'];Q=[{tuple(f)for f in p}for p in d['pages']];E=set.union(*Q);H=d['host'];D=d['local'];J={int(x):y for x,y in d['map'].items()}
 assert n==36 and len(E)==180 and not Q[0]&Q[1]and E==set(map(tuple,d['edges']))
 for p,r in zip(Q,d['rot']):planar_rotation(n,p,r)
 G=set(map(tuple,H['edges']));U=set(range(H['n']));V={e(J[u],J[v])for u,v in D['edges']}
 assert E==G|V and len(set(J.values()))==D['n'] and U&set(J.values())=={J[k]for k in D['ports']}
 assert len(G&V)==5
 # The inherited matching donor has a universal vertex on its 16 labels
 # and independence number at most two on the other 15.
 assert all(e(14,v)in G for v in range(16)if v!=14)
 assert all(any(f in G for f in combinations(T,2))for T in combinations([v for v in range(16)if v!=14],3))
 w=d['equal_input_word'];X,Y=[J[u]for u in D['input']]
 assert w[X]==w[Y]and set(w)==set(range(9))and all(w[u]!=w[v]for u,v in E)
 check(D);O=local_language(D)
 # Four shared labels show exactly three distinct hues at equal inlet.
 # The verified host word gives those hues; any valid local partition
 # extends by permuting names consistently on the single shared tuple.
 assert set(O)==set(d['exact_equal_input_modes'])
 for p,r in zip(d['torso'],d['torso_rot']):planar_rotation(H['n']+14,{tuple(f)for f in p},r)
 print('Verified native 36/180 fallback mount on actual guards', [J[u]for u in D['ports']],':',sorted(O))
if __name__=='__main__':
 for d in json.loads(decompress(b85decode(''.join(Path(__file__).with_name('charts.b85').read_text().split())))):replay(d)
