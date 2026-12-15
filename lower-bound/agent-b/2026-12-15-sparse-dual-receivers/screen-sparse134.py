"""Scope detector for the certified two-receiver theorems."""
import json,sys
from itertools import combinations
from pathlib import Path
base=Path(__file__).resolve().parent
def screen(D):
 old=json.loads((base/'sparse134-donor.json').read_text())
 F=set(map(tuple,old['edges']));E=set(map(tuple,D['edges']))
 if D.get('n')!=31 or not all(0<=u<v<31 for u,v in E)or not {e for e in E if e[1]<29}<=F:
  return 'OUT-OF-SCOPE'
 E|=F  # certify the completion to the known donor, then restrict its colouring
 adjacent=(29,30)in E
 N=[{u for u,v in E if v==a and u<29}for a in (29,30)]
 quiet=set(range(29))-set.union(*N)
 if quiet and not adjacent:
  i=min(quiet);w=list(old['vertex_deletion_words'][i])+[8,8];w[i]=8
  assert all(w[u]!=w[v]for u,v in E)
  return dict(status='NINE',word9=w,reason='one donor site misses both receivers')
 if len(E)>174:return 'OUT-OF-SCOPE'
 if any(all((u,v)in F for u,v in combinations(Q,2))for S in N for Q in combinations(sorted(S),7)):
  return 'OUT-OF-SCOPE'
 if adjacent and any(all((u,v)in F for u,v in combinations(Q,2))for Q in combinations(sorted(N[0]&N[1]),6)):return 'OUT-OF-SCOPE'
 return dict(status='NINE',reason='certified sparse two-receiver theorem',replay='replay-sparse134.py'+(' --adjacent' if adjacent else ''))
if __name__=='__main__':
 if len(sys.argv)==1:
  d=json.loads((base/'sparse134-donor.json').read_text())
  cert=screen(dict(n=31,edges=d['edges']))
  assert cert['status']=='NINE' and len(cert['word9'])==31
  print('uncovered-site certificate tested')
 else:print(json.dumps(screen(json.loads(Path(sys.argv[1]).read_text())),separators=(',',':')))
