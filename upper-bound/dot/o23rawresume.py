import json,glob
from concurrent.futures import ProcessPoolExecutor,as_completed
from o23rawver2 import check
seen=set()
for f in glob.glob('/tmp/o23rawverify*.log'):
 for line in open(f):
  try:
   d=json.loads(line)
   if d[0]=='raw'and 'FAIL'not in d[2]:seen.add(tuple(d[1][:3]))
  except Exception:pass
D=[json.load(open(f))for f in glob.glob('/tmp/o23rawmerged/*.json')]
jobs=[('raw',d)for d in D if(d['E'],d['g'],d['hu'])not in seen]
with ProcessPoolExecutor(max_workers=5)as pool:
 fs=[pool.submit(check,j)for j in jobs]
 for f in as_completed(fs):print(json.dumps(f.result()),flush=True)
