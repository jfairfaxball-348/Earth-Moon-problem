from pathlib import Path
import json

def check(data):
 for d in data:
  n=d['n']; E={tuple(e) for e in d['edges']}
  assert n==41 and len(E)==len(d['edges'])==219
  assert all(0<=a<b<n for a,b in E) and (13,14) in E
  V={v for v,w in d['reset_words']}
  assert V==set(range(39))-{13,14} and len(V)==len(d['reset_words'])
  for v,w in d['reset_words']:
   assert len(w)==n and set(w)<=set(range(8)) and w[13]==6 and w[14]==7
   assert all(w[a]!=w[b] for a,b in E if v not in (a,b))
  room=6*(n+1)-12-len(E)
  assert (len(V),room)==(37,21)
  print(f'checked {len(V)} reset sites; intact one-vertex edge budget {room}')

if __name__=='__main__':
 check(json.loads(Path(__file__).with_name('receipts.json').read_text()))
