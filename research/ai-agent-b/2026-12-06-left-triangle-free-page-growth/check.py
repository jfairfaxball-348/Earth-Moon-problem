"""Check the numerical old-slack hypotheses for the seven-label reduction."""
import gzip,json,sys
from pathlib import Path
q=json.loads(Path(sys.argv[1]).read_text())['root']
r=json.loads(gzip.decompress(Path(sys.argv[2]).read_bytes()))['root']
L=q['old_labels'];n=q['n'];I={v:j for j,v in enumerate(L)}
E={tuple(e) for e in q['edges']};assert n==len(I)==19 and len(E)==95
assert E=={(I[x],I[y]) for i in (1,2) for x,y in r[f'edges_part{i}'] if x in I and y in I}
assert [L[i] for i in q['ports']]==[7,8]
s=6*n-12-len(E);assert s==7 and s%3
k=s//3;assert k==2
print('old slack',s,'total old excess-component cap',k,'connected-old new cap',s-2,'general new cap',s-2+k)
