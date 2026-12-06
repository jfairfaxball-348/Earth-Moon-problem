"""Independent replay of complete induced density and saturation-separator sieve."""
import argparse,collections,json,subprocess
from pathlib import Path
import networkx as nx
def dump(p,x):
 Path(p).write_text(json.dumps(x,indent=2)+'\n')

def main():
 p=argparse.ArgumentParser();p.add_argument('--atlas',required=True);p.add_argument('--out',required=True)
 p.add_argument('--engine',default='./sieve');a=p.parse_args()
 D=Path(a.out);D.mkdir(parents=True,exist_ok=True);rows=[]
 for f in sorted(Path(a.atlas).glob('root-*.json')):
    x=json.load(open(f));E=x['old_edges'];n=x['n'];U=x['unavoidable']
    args=' '.join(map(str,[n,len(E),x['hi'],len(U)]+[a for e in E for a in e]+U))
    r=subprocess.run([a.engine],input=args,capture_output=True,text=True,timeout=15,check=True)
    C=collections.Counter();remain=[];examples={}
    G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(E);seen=set()
    for u,row in zip(U,r.stdout.splitlines(),strict=True):
       v,w,kind=map(int,row.split());assert u==v
       C[kind]+=1
       if kind==0:remain.append(u);continue
       B=G.subgraph([v for v in range(n) if w>>v&1]);k=len(B)
       t=B.number_of_edges()+2*(u&w).bit_count()+1
       if kind==1:assert t>6*k
       else:
          assert kind==2 and t>=6*k
          if w not in seen:assert nx.node_connectivity(B)<=2;seen.add(w)
       if kind not in examples:examples[kind]=[u,w,t,6*k]
    j=dict(root=x['name'],supports=len(U),density=C[1],separator=C[2],survivors=len(remain),examples=examples)
    rows.append(j);print(j,r.stderr.strip(),flush=True);dump(str(D/f.name),dict(**j,remaining=remain))
 out=dict(roots=rows)
 assert json.loads(Path(__file__).with_name('summary.json').read_text())==json.loads(json.dumps(out))
 dump(str(D/'status.json'),out)
if __name__=='__main__':main()
