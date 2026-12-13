"""Generate and verify the 64/369 exact-ten odd single-slot demand assembly."""
from itertools import combinations
import json
from pathlib import Path
def K(U):return set(combinations(sorted(U),2))
def e(a,b):return tuple(sorted((a,b)))
def source(mode=2):
 if mode==1:return short_source()
 if mode==3:return slack_source()
 B=range(8); gaps=[(0,1),(2,3)]
 # Slot zero below in the colour word, but local label 8 in the graph.
 slot=8;W=[list(range(9,15)),list(range(15,21))]
 A=[21,22];C=list(range(21))
 F=K(B)-set(gaps);w=[1,1,2,2,3,4,5,6,0]+[None]*12
 for (x,y),T in zip(gaps,W):
  V=[slot]+T;F|=K(V)|{e(x,z)for z in V[:3]}|{e(y,z)for z in V[3:]}
  assert w[x]==w[y]
  for z,h in zip(T,[h for h in range(1,8)if h!=w[x]]):w[z]=h
 assert len(F)==82 and len(w)==21 and set(w)==set(range(8)) and all(w[u]!=w[v]for u,v in F)
 # In seven colours the centre equates some gap. The K7 wing on it
 # then sees that common colour at every site and needs eight colours.
 # All old sites but slot see both actual distinct apexes.
 E=F|{e(v,h)for v in C if v!=slot for h in A}|{tuple(A)}
 assert len(E)==123 and w.count(0)==1
 assert all((w+[0,8])[u]!=(w+[0,8])[v]for u,v in E)
 return E,w,slot,A
def short_source():
 # One split wing and true common old slot 2; its x-contact is
 # duplicated in the centre and wing, not counted twice.
 B=range(8);V=[2]+list(range(8,14));slot=2;A=[14,15]
 F=(K(B)-{(0,1)})|K(V)|{e(0,v)for v in V[:3]}|{e(1,v)for v in V[3:]}
 w=[1,1,0,2,3,4,5,6]+list(range(2,8))
 assert len(F)==54 and len(w)==14 and set(w)==set(range(8)) and all(w[u]!=w[v]for u,v in F)
 E=F|{e(v,h)for v in range(14)if v!=slot for h in A}|{tuple(A)}
 assert len(E)==81 and w.count(0)==1
 assert all((w+[0,8])[u]!=(w+[0,8])[v]for u,v in E)
 return E,w,slot,A
def slack_source():
 # A third split wing removes the old private K7 edge (15,16).
 # The original touched leaf is no longer a K7, so two real outlet
 # occurrences suffice despite the growth. Relabel old sites after merge.
 B=set(range(8));gaps=[(0,1),(2,3),(15,16)]
 W=[list(range(8,15)),list(range(15,22)),list(range(22,29))]
 F=K(B)-set(gaps[:2]);A=[28,29];m=list(range(29));R=[8,22]
 for (u,v),T in zip(gaps,W):
  F|=K(T)|{e(u,x)for x in T[:3]}|{e(v,x)for x in T[3:]}
 F.remove(gaps[2]);assert len(F)==109
 M={u:(8 if u==22 else u-int(u>22))for u in m}
 U={e(M[u],M[v])for u,v in F};assert len(U)==109
 w=[-1]*len(m)
 w[:8]=[1,1,2,2,3,4,5,6];w[8]=w[22]=0
 for z,h in zip(W[0][1:],range(2,8)):w[z]=h
 w[15:22]=[1,1,3,4,5,6,7]
 for z,h in zip(W[2][1:],range(2,8)):w[z]=h
 assert all(w[u]!=w[v]for u,v in F)and set(w)==set(range(8))
 w=[w[u]for u in m if u!=22]
 E=U|{e(v,h)for v in range(28)if v!=8 for h in A}|{tuple(A)}
 assert len(E)==164 and w.count(0)==1
 assert all((w+[0,8])[u]!=(w+[0,8])[v]for u,v in E)
 return E,w,8,A
def target(mode=2):
 E,w,t,A=source(mode);U=K(range(3));H=[0,8,9,0];C=[0,1,2];S=3;n=4;maps=[]
 for a,b in sorted(U):
  M={A[0]:a,A[1]:b,t:S}
  for x in range(len(w)+2):
   if x not in M:M[x]=n;n+=1;H.append(w[x])
  assert len(M)==len(set(M.values()))==len(w)+2
  maps.append(sorted(M.items()))
  U|={e(M[u],M[v])for u,v in E}
 assert (n,len(U))=={1:(43,243),2:(64,369),3:(85,492)}[mode]and set(H)==set(range(10))
 assert all(H[u]!=H[v]for u,v in U)
 # Any proper nine-word gives distinct colours to each apex edge. If
 # neither equals slot, each must use an absent old hue, but the old
 # graph leaves at most one absent hue. Each edge therefore has exactly
 # one end of the slot hue, which is a 2-colouring of the anchor triangle.
 return dict(n=n,edges=sorted(U),word10=H,maps=maps,anchors=C,slot=S)
if __name__=='__main__':
 for mode,name in ((1,'short.json'),(2,'target.json'),(3,'slack.json')):
  d=target(mode);p=Path(__file__).resolve().parent/name
  if p.exists():assert json.loads(p.read_text())==json.loads(json.dumps(d))
  else:p.write_text(json.dumps(d,separators=(',',':'))+'\n')
  print('exact ten, one shared outlet, odd cover',d['n'],len(d['edges']))
