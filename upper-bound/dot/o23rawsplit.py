import json,subprocess,tempfile,hashlib
from concurrent.futures import ProcessPoolExecutor,as_completed
from o23rawver2 import list_proof,E
D=json.load(open('/tmp/o23rawmerged/88-2-4.json'))
def run(spec):
 r,h=spec;C=list_proof(D,'raw')
 # CNF true variable ID1; initial missing vars in E order are ID2..40.
 m={p:i+2 for i,p in enumerate(E)}
 for L,k in [(list(m.values()),r),([x for p,x in m.items()if p[1]in(6,7)],h)]:
  C.ge(L,k);C.le(L,k)
 data=C.out();sha=hashlib.sha256(data.encode()).hexdigest()
 with tempfile.TemporaryDirectory()as t:
  f=t+'/x.cnf';p=t+'/x.drat';open(f,'w').write(data)
  out=subprocess.run(['/tmp/cadical-rel-1.7.4/build/cadical','-q',f,p],stdout=subprocess.PIPE)
  if out.returncode!=20:return spec,'FAIL',out.returncode
  out=subprocess.run(['/tmp/drat-trim-master/drat-trim',f,p],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
  if b's VERIFIED'not in out.stdout:return spec,'DRAT_FAIL',out.returncode,out.stdout.decode()
 return spec,sha,len(C.C),C.n
if __name__=='__main__':
 jobs=[(r,h)for r in range(9)for h in range(r+1)]
 with ProcessPoolExecutor(max_workers=5)as pool:
  fs=[pool.submit(run,j)for j in jobs]
  for f in as_completed(fs):print(json.dumps(f.result()),flush=True)
