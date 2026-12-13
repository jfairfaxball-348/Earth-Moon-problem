"""Native rim aliases and a guarded tile with one named fallback."""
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
from rotation import edge,edges,sheet
from controls import geom,word
def K(A):return set(combinations(sorted(A),2))
def load(k):return json.loads(decompress(b85decode(''.join((P/k).read_text().split()))))
def local(q,E,kind):
 d=q['source'];old=geom(d);word(d,old,9);assert d['n']==31 and E<=old
 z,p=d['held'];assert (z,p)==(30,29)
 h=q['hinge'];M=dict(q['tile_map']);assert M[0]==h and M[1]==31 and M[2]==q['extra_quiet' if kind=='alias' else 'outlet']==32
 S=set(d['source']['proxy_sites']);assert h not in S|set(d['quiet']) and all(h not in e for e in E if S&set(e))
 if kind=='alias':
  n,missing=9,{(0,1)}
  assert M[3]==q['guard']==d['quiet'][0]
  assert set(M.values())&set(range(31))=={h,M[3]}
  assert not q.get('removed_apex_spokes')
 else:
  n,missing=10,{(0,1),(2,9),(3,9)}
  assert M[9]==z and set(M.values())&set(range(31))=={h,z}
 assert set(M)==set(range(n)) and len(set(M.values()))==n
 T=[edges(p0,n)for p0 in q['tile_pages']]
 assert set.union(*T)==K(range(n))-missing and not T[0]&T[1]
 assert all(2 not in e and (kind!='alias' or 3 not in e)for e in T[0])
 if kind=='backup':assert (0,9)in T[0] and (1,9)in T[1]
 V=[set(),set()];U=(set(range(29))|set(M.values()))-{z};H=set()
 remove=edges(q.get('removed_apex_spokes',[]),31)
 assert remove<=old and all(z in e and p not in e for e in remove)
 for i,Q0 in enumerate(d['pages']):
  def f(u):return 31 if i and u==h else u
  for a,b in edges(Q0,31)-remove:
   v=edge(f(a),f(b));V[i].add(v)
   if (a,b) in E:H.add(v)
  V[i]|={edge(M[a],M[b])for a,b in T[i]}
  H|={edge(M[a],M[b])for a,b in T[i]if a<9 and b<9}
 F=geom(q);word(q,F,9)
 assert V==[edges(x,q['n'])for x in q['pages']] and H<={e for e in F if set(e)<=U} and U==set(q['old'])
 assert all(32 not in e for e in V[0])
 for i in range(2):
  r=d['quiet'][1-i]
  sheet(q['n'],V[i]|{edge(z,r)},q['mouth_rot'][i])
  assert all(d['quiet'][i] not in e for e in V[i])
 for a,b in H:
  if a in S:assert edge(p,b)in F
  if b in S:assert edge(p,a)in F
 assert edge(z,p)in F
 # In an ordinary eight-word, the cut K9 forces equality of a,b.
 # Reuniting their hues correctly eight-colours E regardless of aliases.
 return F,U,S
def arm_word_checks(d,E,kind):
 F=geom(d);word(d,F,9)
 source='locals';c='central_pages' if kind=='alias' else 'centre'
 L=[local(q,E,kind)for q in d[source]]
 B=[edges(x,6)for x in d[c]];R=set(range(2,6))
 assert set.union(*B)==K(range(6)) and set(product(range(2),R))<=B[0]&B[1]
 Sets=[];port=[]
 for i,(row,sw,j) in enumerate(d['maps']):
  _,U,S=L[j];g=d[source][j];M=dict(row);k=i//4;r=i%4;a,b=g['source']['quiet'][::1-2*sw]
  assert set(M)==set(range(g['n'])) and len(set(M.values()))==g['n']
  assert (M[30],M[a],M[b])==(k,2+r,2+((r-1)%4))
  port.append(M[32]);Sets.append({M[u]for u in U})
  for h,w in enumerate(g['pages']):B[h^sw]|={edge(M[a],M[b])for a,b in w}
  if kind=='backup':
   assert edge(k,M[33])not in F
  else:
   assert edge(M[32],M[g['guard']])in F
 B[1]-=B[0];assert B==[edges(q,d['n'])for q in d['pages']]
 assert len(Sets)==8 and port[:4]==port[4:]==d['ports'] and len(set(port))==4
 assert all((a&b)-R==({port[i]}if j==i+4 else set())for (i,a),(j,b)in combinations(list(enumerate(Sets)),2))
 if kind=='alias':
  assert all(sum(edge(x,r)in F for r in R)==2 for x in port[:4])
 words=d['sharp_words' if kind=='alias'else 'demand_words']
 assert set(words)=={'equal','first','second'}
 for mode in words:
  w=words[mode];q=int(mode=='second');same=mode=='equal';a=F-{(0,1)}if same else F
  word({'n':d['n'],'word9':w},a,9);assert w[0]==0 and w[1]==int(not same) and all(w[v]==q for v in port)
  count=sum(any(w[u]==w[i//4]for u in S-set(port))for i,S in enumerate(Sets))
  assert count==(0 if same else 4)
 print(kind,d['n'],len(F),'exact four-vs-zero fallback retained')
if __name__=='__main__':
 E=prior.donor()
 for k in ('alias','backup'):arm_word_checks(load(k+'.b85'),E,k)
