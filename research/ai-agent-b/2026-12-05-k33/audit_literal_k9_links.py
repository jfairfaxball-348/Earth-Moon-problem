import argparse,itertools,json
from pathlib import Path

def check(h):
 E={tuple(x) for x in h['edges']};V=set(range(h['n']));t=h['literal_obstruction']
 def e(a,b):return tuple(sorted((a,b)))
 def cl(X,k):return len(X)==k and X<=V and all(e(a,b) in E for a,b in itertools.combinations(X,2))
 if t['kind']=='K9':
  assert cl(set(t['vertices']),9);return
 assert t['kind']=='Paper 13 K9 linking'
 y=set(t['Y']);a=t['a'];assert cl(y,8) and a in V-y
 C={u for u in y if e(a,u) not in E};D={int(v):set(w) for v,w in t['merged_cliques'].items()}
 assert C and set(D)==C
 for c,Q in D.items():
  assert cl(Q,8) and not Q&(y|{a})
  assert all(e(a,z) in E or e(c,z) in E for z in Q)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('inputs',nargs='+');p.add_argument('--out',required=True);a=p.parse_args();rows=[]
 for f in a.inputs:
  h=json.loads(Path(f).read_text())
  if h['literal_obstruction']['kind'] in ('K9','Paper 13 K9 linking'):
   check(h);rows.append({'file':f,'proof':h['literal_obstruction']['kind']})
 Path(a.out).write_text(json.dumps({'checked':len(rows),'source_lemma':'https://rstation.ai/problems/earth_moon/papers/13','rows':rows},indent=2))
