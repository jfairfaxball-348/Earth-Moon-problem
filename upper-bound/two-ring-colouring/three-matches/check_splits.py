"""No SAT solver needed. Rebuild the formulas and check the RUP files."""
from surfaces import formula
from matrices import matrices,build
from blocks import check_layers
import gzip,subprocess
cases={''.join(map(str,m)):m for m in matrices()}
assert sorted(cases)==['0120','0210','1011','1101','1110','2001']
for key,m in cases.items():
    labels=[]
    n,C=formula(m,labels=labels)
    print(key,len(C),'clauses',flush=True)
    if key in ('1011','1101'):
        _,P,F=check_layers(key)
        truth={i if t in P[0] else -i for i,t in enumerate(sorted(build(m)),1)}
        for l,fs in enumerate(labels):
            for t,i in fs.items():
                truth.add(i if t in F[l] else -i)
        assert len(truth)==n and all(set(c)&truth for c in C)
        print(key,'positive control passed')
        continue
    s=f'{n} {len(C)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in C)
    with gzip.open(key+'.rup.gz','rb') as f:
        subprocess.run(['./rup'],input=s.encode()+f.read(),check=True)
