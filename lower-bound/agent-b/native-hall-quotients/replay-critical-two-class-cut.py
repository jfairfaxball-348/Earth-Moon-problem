"""Usage: replay-critical-two-class-cut.py donor.json A1427.json B1428.json A1431-packet.json [drat-trim]"""
import itertools as I
import json,subprocess,sys,tempfile
from pathlib import Path

root=Path(__file__).parent
def read(p):return json.loads(Path(p).read_text())
donor,a,b,packet=map(read,sys.argv[1:5])
z=read(root/'critical-two-class-cut.json')
S,T=map(set,z['classes']);K=37
assert S=={2,13,21,32} and T=={10}
start,control=map(packet.__getitem__,('start','control'))
def E(g):return {tuple(e)for e in g['edges']}
old=E(donor)
assert old=={(u,v)for u,v in E(start)if v<K}
assert old<=E(a) and old<=E(b) and E(start)<E(control)
assert all(not any(set(e)<=q for e in E(control))for q in (S,T))
for g,w in [(donor,z['words'][0]),(a,z['other_A_1427']),(b,z['words'][2])]:
    assert len(w)==g['n'] and set(w)==set(range(9))
    assert all(w[u]!=w[v]for u,v in E(g))
    assert {u for u in range(K)if w[u]==7}==S and {u for u in range(K)if w[u]==8}==T
Q=z['clique'];assert len(Q)==len(set(Q))==6 and not set(Q)&(S|T)
edges=sorted(E(start));assert set(I.combinations(sorted(Q),2))<=set(edges)
n=start['n'];C=lambda u,k:9*u+k+1
F=[tuple(C(u,k)for k in range(9))for u in range(n)]
F += [(-C(u,k),-C(u,j))for u in range(n)for k,j in I.combinations(range(9),2)]
F += [(-C(u,k),-C(v,k))for u,v in edges for k in range(9)]
F += [(C(u,k)if u in W else -C(u,k),)for W,k in [(S,7),(T,8)]for u in range(K)]
F += [(C(u,k),)for k,u in enumerate(Q)]
with tempfile.TemporaryDirectory()as d:
    path=Path(d)/'fibre.cnf'
    path.write_text(f'p cnf {9*n} {len(F)}\n'+'\n'.join(' '.join(map(str,c))+' 0'for c in F)+'\n')
    check=subprocess.run([sys.argv[5] if len(sys.argv)>5 else 'drat-trim',str(path),str(root/'critical-two-class-trimmed.drat')],capture_output=True,text=True)
    assert check.returncode==0 and 's VERIFIED'in check.stdout,check.stdout+check.stderr
print('Exact two-class cut verified on A #1431 start and inherited by control, but not #1427 or B #1428.')
