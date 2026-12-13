"""Literal reconstruction; the two-page exclusion is the human proof in README."""
from itertools import combinations
from pathlib import Path
import json
P=Path(__file__).resolve().parent
def K(V):return set(combinations(sorted(V),2))
def e(a,b):return tuple(sorted((a,b)))
def replay(path,n,m,deleted):
 d=json.loads((P/path).read_text());assert d['n']==n
 A=d['anchors']; Q={0,1}; F=K(A); U=set(Q); Seen=[]
 assert len(A)==len(set(A))==6 and set(A).isdisjoint(Q)
 for r in d['maps']:
  M=dict(r);V=set(M.values());I=set(range(11))-deleted; B=[M[i]for i in (9,10)]
  assert set(M)==I and len(M)==len(V)and {M[2],M[3]}==Q
  assert V&U==Q
  U|=V;Seen.extend(B)
  old=set(range(9))-deleted
  panel=(K(old)-{(0,1)})|{(9,10)}|{(u,b)for u in old-{2,3}for b in (9,10)}
  assert len(panel)==(50 if not deleted else 41)
  assert K(range(1,9))<=panel
  F|={e(M[u],M[v])for u,v in panel}
 assert set(Seen)==set(A) and len(Seen)==6 and U==set(range(n))
 assert len(d['edges'])==len(F)==m and {tuple(f)for f in d['edges']}==F
 w=d['word10'];assert len(w)==n and set(w)==set(range(10)) and all(w[u]!=w[v]for u,v in F)
 for h in (9,10):
  for cut in (2,3):
   assert K((*range(1,9),h))<=panel|{(2,h),(3,h)}
   assert (cut,h)not in panel
 print(n,m,'exact ten: six distinct anchor colours; each disjoint pair needs a shared slot; exhibited ten-word')
if __name__=='__main__':
 replay('target.json',29,160,set())
 replay('reduced.json',26,133,{0})
