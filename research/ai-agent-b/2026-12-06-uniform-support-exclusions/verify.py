"""Exact shared-clique colour atlas with independent clique/cut/palette samples."""
import argparse,itertools as it,json,random,subprocess,threading
from pathlib import Path
import networkx as nx
from pysat.solvers import Solver
from pysat.formula import CNF

def dump(p,x):
 Path(p).write_text(json.dumps(x,separators=(',',':'))+'\n')

def oracle(S,seconds,assumptions):
 t=threading.Timer(seconds,S.interrupt);t.daemon=True;t.start()
 try:return S.solve_limited(assumptions=assumptions,expect_interrupt=True)
 finally:t.cancel();S.clear_interrupt()

def cnf(n,E,k,pivot=False):
 I={(u,c):u*k+c+1 for u in range(n) for c in range(k)};C=CNF()
 for u in range(n):
    C.append([I[u,c] for c in range(k)])
    C.extend([-I[u,a],-I[u,b]] for a,b in it.combinations(range(k),2))
 for u,v in E:C.extend([-I[u,c],-I[v,c]] for c in range(k))
 return C,I

def main():
 p=argparse.ArgumentParser();p.add_argument('--atlas',required=True);p.add_argument('--out',required=True)
 p.add_argument('--engine',default='./atlas');p.add_argument('--samples',type=int,default=7)
 p.add_argument('--seed',type=int,default=202612060344);a=p.parse_args();r=random.Random(a.seed);D=Path(a.out);D.mkdir(parents=True,exist_ok=True)
 rows=[];inputs=[]
 for f in sorted(Path(a.atlas).glob('root-*.json')):
    x=json.load(open(f));n=x['n'];m=len(x['old_edges']);u,v=x['cut'];M=lambda Q:sum(1<<w for w in Q)
    inputs.append(' '.join(map(str,[n,m,u,v,x['hi'],M(x['left']),M(x['right'])]))+'\n'+'\n'.join(f'{i} {j}' for i,j in x['old_edges']));rows.append(x)
 raw=subprocess.run([a.engine],input=str(len(inputs))+'\n'+'\n'.join(inputs)+'\n',capture_output=True,text=True,check=True,timeout=90)
 W=list(map(json.loads,raw.stdout.splitlines()));assert len(W)==len(rows)
 R=[]
 for x,ss in zip(rows,W):
    n=x['n'];E={tuple(e) for e in x['old_edges']};G=nx.Graph(E);q0=next(z for z in ss if z['k']==2)
    assert q0['pressure']==len(x['unavoidable'])==q0['clique'] and not q0['masks']
    M=[sum(1<<v for v in A) for A in nx.find_cliques(G)]
    C,I=cnf(n,E,9,pivot=False);facts=[]
    with Solver(name='g4',bootstrap_with=C.clauses) as P:
       for z in ss:
          k=z['k'];V=z['masks'];assert z['pressure']==z['clique']+z['cut']+len(V)
          assert all(s>>n==0 and z['lo']<=s.bit_count()<=z['hi'] for s in V) and len(set(V))==len(V)
          assert all(not any((mask&s).bit_count()>=9-k for mask in M) for s in V)
          X=z['clique_masks'];assert len(X)==len(set(X))==z['clique']
          assert all(any((mask&s).bit_count()>=9-k for mask in M) for s in X)
          for s in r.sample(V+X,min(a.samples,len(V)+len(X))):
             # At most 9-k support colours means 0..8-k inclusive.
             ass=[-I[u,w] for u in range(n) if s>>u&1 for w in range(9-k,9)]
             o=oracle(P,.9,ass)
             if o is None:o=oracle(P,2.5,ass)
             assert o is False,(x['name'],k,s,o)
          facts.append(dict(**{k0:v0 for k0,v0 in z.items() if k0 not in ('masks','clique_masks')},survivors=len(V)))
    row=dict(root=x['name'],n=n,counts=facts);R.append(row)
    three=next(z for z in ss if z['k']==3)
    pressure3=sorted(s for s in three['clique_masks']+three['masks'] if s.bit_count()<=8)
    assert all(any((j&s).bit_count()>=7 for j in M) for s in pressure3)
    print(x['name'],len(pressure3),'stronger K7 support checks',flush=True)
    dump(str(D/(x['name']+'.json')),dict(**row,old_edges=sorted(E),colour_pressure_3_small=pressure3,
         by_k=[{k0:v0 for k0,v0 in z.items() if k0!='clique_masks'} for z in ss]))
    print(x['name'],[(z['k'],z['pressure'],z['clique'],z['cut'],z['survivors']) for z in facts],flush=True)
 output=dict(roots=R)
 assert json.loads(Path(__file__).with_name('summary.json').read_text())==output
 dump(str(D/'status.json'),output)
 data=[(b'GUZ~~{',8,23),(b'HEnbv~~',9,27),(b'HQjRv~~',9,26)]
 for code,n,m in data:
    H=nx.from_graph6_bytes(code)
    assert len(H)==n and H.number_of_edges()==m
 print('verified',len(data),'labelled catalogue edge counts')
if __name__=='__main__':main()
