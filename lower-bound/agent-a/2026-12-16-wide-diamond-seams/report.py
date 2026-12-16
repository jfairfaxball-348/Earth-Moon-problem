"""Read the exact equality-mask tally and cross-check the published controls."""
import json,sys
from pathlib import Path
R=Path(__file__).resolve().parent
rows=[tuple(map(int,x.split()))for x in sys.stdin]
assert [k for k,_,_ in rows]==list(range(256))
def totals(mask,spoke,seam):
 return tuple(sum(row[i]for row in rows if row[0]//64==spoke+2*seam and not (row[0]&63)&mask)for i in (1,2))
assert totals(0,0,0)==(589952160000,225216827712)
for f in ('fixed','spoke'):
 d=json.loads((R/(f+'.json')).read_text())
 t,n=totals(d['mask'],d['spoke'],d['seam'])
 assert n==d['extendable_donor_partitions']
 print(f,t,n)
print('right-seam diagnostic only (introduces a K8):',totals(9,1,1))
