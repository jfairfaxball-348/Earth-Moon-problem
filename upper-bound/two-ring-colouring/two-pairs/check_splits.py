"""No SAT solver needed. Rebuild the formulas and check the RUP files."""
from cnf import formula
from templates import matrices
import gzip,json,subprocess
from pathlib import Path
if not __debug__:
    raise SystemExit('Run without -O')
assert matrices()==[(2,1,0,2),(2,1,1,1),(2,2,1,0),(3,0,0,2),(3,1,0,1),(3,1,1,0)]
for m in matrices():
    key=''.join(map(str,m))
    if key=='3110':
        continue
    cuts=json.loads(Path('cuts.json').read_text()) if key=='3002' else []
    n,clauses=formula(m,cuts)
    print(key,len(clauses),'clauses',flush=True)
    header=f'{n} {len(clauses)}\n'
    body=''.join(' '.join(map(str,c))+' 0\n'for c in clauses)
    with gzip.open(key+'.rup.gz','rb') as f:
        subprocess.run(['./rup'],input=(header+body).encode()+f.read(),check=True)

# Positive control. Construct a satisfying assignment of the same encoding
# from the original rotation certificates, allowing only the declared symmetries.
from itertools import product
from blocks import data, check_layers, order
from templates import build

n,P,F=check_layers('X')
m=(3,1,1,0)
images=data['map3110'][:]
def seen(t,layer):
    return order(images[v] for v in t) in P[layer]
flip=0 if seen((0,2),0) else 1
for group in [(4,5,6),(7,8,9)]:
    seq=sorted(group,key=lambda v:tuple(seen((j,v),flip) for j in range(4)))
    labels=[images[v]for v in seq]
    for v,x in zip(group,labels):
        images[v]=x
labels=[]
vcount,conditions=formula(m,labels=labels)
truth={i if seen(t,flip) else -i for i,t in enumerate(sorted(build(m)),1)}
for layer,table in enumerate(labels):
    for t,i in table.items():
        truth.add(i if order(images[v] for v in t) in F[layer^flip] else -i)
free=sorted(set(range(1,vcount+1))-{abs(x)for x in truth})
assert len(free)==10
pending=[set(c)for c in conditions if not set(c)&truth]
assert any(all(clause & set(bits)for clause in pending)
           for bits in product(*[(v,-v)for v in free]))
print('3110 positive control. Original rotations satisfy the planar split constraints.')
