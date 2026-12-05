"""Replay the two additional saturated-shell exclusions."""
import argparse,gzip,json,subprocess,sys
from pathlib import Path
def load(p):return json.loads(gzip.decompress(Path(p).read_bytes()))
def main():
 p=argparse.ArgumentParser();p.add_argument('--out',default='replay');p.add_argument('--seconds',type=float,default=45);a=p.parse_args()
 R=Path(__file__).resolve().parent;D=Path(a.out).resolve();D.mkdir(exist_ok=True)
 M=R.parent/'2026-12-05-E4-saturated-shell';U=R.parent/'2026-12-05-residual-two-exchanges'/'residual_graphs.json.gz'
 arch={x['id']:x for x in load(U)}
 Z=load(R/'shells.json.gz');assert len(Z)==2
 for v in Z:
   h=v['graph'];name=h['id'];assert name in ('RX0','RX4') and h==arch[name]
   P=D/name;P.mkdir(exist_ok=True);A=P/'graph.json';B=P/'shell.json'
   A.write_text(json.dumps(h));B.write_text(json.dumps([{'input':str(A),'certificate':v['shell']}]))
   S=P/'profiles';T=P/'geometry'
   subprocess.run([sys.executable,str(M/'saturated_shell_profiles.py'),str(A),str(B),'--out',str(S),'--labels-only','--seconds',str(a.seconds)],check=True)
   H=json.loads((S/'status.json').read_text());assert H['state']=='finished' and H['labels_only']
   y={'RX0':(16716,40),'RX4':(16124,33)}[name];assert (H['stats']['complete_profiles'],H['unresolved'])==y
   subprocess.run([sys.executable,str(M/'fixed_shell_quads.py'),str(A),str(B),str(S/'unresolved.json'),'--out',str(T),'--seconds',str(a.seconds),'--case-seconds','3'],check=True)
   Z1=json.loads((T/'status.json').read_text())
   assert Z1['state']=='finished' and Z1['profile_source_exhaustive'] and Z1['stats'].get('UNSAT')==Z1['unresolved_input']==H['unresolved']
   print(f'VERIFIED {name} cannot be split into two planar layers: {y[0]} label profiles, {y[1]} exact models',flush=True)
if __name__=='__main__':main()
