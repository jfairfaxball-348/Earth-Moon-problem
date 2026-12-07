import json,subprocess
from pathlib import Path
import networkx as nx
P=Path(__file__).parent
r=json.loads((P/'donors.json').read_text())['21'];t=json.loads((P/'residual-target-64-367.json').read_text());C=set(range(21))-set(t['donors'][0]['residual']);out=[]
for j in (0,1):
 A0=list(map(tuple,r[['edges_part1','edges_part2'][j]]));B=list(map(tuple,r[['edges_part1','edges_part2'][1-j]]))
 for back in [None,*A0]:
  A=[e for e in A0 if e!=back];G=nx.Graph(A);G.add_nodes_from(range(21))
  for w in [-1]+sorted(set(nx.isolates(G))&C):
   S=[(v,21) for v in sorted(C-{w})]+([back] if back else [])
   s='\n'.join([f'22 {len(A)} {len(B)} {len(S)} 200000',*('%d %d'%e for e in A+B+S),str(w)])+'\n'
   p=subprocess.check_output([str(P/'monotone')],input=s.encode()).decode()
   out.append(dict(destination=j,backward=back,isolated_spoke=w,result=p))
   (P/'transfer-replay.json').write_text(json.dumps(out,indent=2))
   if p.startswith('FOUND'):print(out[-1],flush=True);raise SystemExit('FOUND: independently verify')
assert sum(x['backward'] is None for x in out)==4 and len(out)==202
assert all(x['result'].startswith('EXHAUSTED') for x in out), 'CAPPED is not exclusion'
print('202 exhausted cases PASS')
