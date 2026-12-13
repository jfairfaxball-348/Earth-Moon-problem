"""Independent replay of actual fallbacks eliminated by a real guard contact."""
import json
from pathlib import Path
from gzip import decompress
from base64 import b85decode
from rotcheck import e,planar_rotation
from hostcheck import local_language
from rootcheck import verify
def word(w,E,n):
 assert len(w)==n and all(0<=c<9 for c in w) and all(w[u]!=w[v]for u,v in E)
def replay(d):
 b=d['root'];verify(b);n=d['n'];h=b['source_graph'];D=h['local']
 X={int(u):v for u,v in h['map'].items()};J={int(u):v for u,v in b['label_map'].items()}
 F=[e(J[X[u]],J[X[v]])for u,v in [D['output'],*D['missing']]]
 assert F==list(map(tuple,d['flags'])) and e(J[X[0]],J[X[1]])[0]==e(J[X[0]],J[X[1]])[1]
 E=set(map(tuple,b['edges']));K=set(map(tuple,d['edges']));p=tuple(d['held'])
 assert p in F[1:] and p not in E and K==E|{p}
 Q=[set(map(tuple,q))for q in d['pages']]
 assert not Q[0]&Q[1] and K==set.union(*Q)
 for q,r in zip(Q,d['rot']):planar_rotation(n,q,r)
 before=local_language(D)
 # Every ordinary word of the folded root is a word at equal inlet in
 # the split local cell. Conversely each local pattern extends to the
 # checked host, which meets it in three distinct colours only.
 assert set(before)==set(d['old_modes'])=={'001','010','100','101','110'}
 i=F.index(p);after={w for w in before if w[i]=='0'}
 assert after==set(d['after_modes']) and len(after)==3 and '000' not in after
 for L,edges in [(d['old_modes'],E),(d['after_modes'],K)]:
  for s,w in L.items():
   word(w,edges,n);assert s==''.join(str(int(w[u]==w[v]))for u,v in F)
 w=d['equal_before'];word(w,E,n);assert w[p[0]]==w[p[1]]
 print(n,len(K),'actual guarded root',p,'remaining whole nine-modes',sorted(after))
if __name__=='__main__':
 x=json.loads(decompress(b85decode(''.join(Path(__file__).with_name('charts.b85').read_text().split()))))
 for a in x:replay(a)
