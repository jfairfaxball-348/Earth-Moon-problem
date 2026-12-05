"""Replay the saturated shell certificate in two finite passes."""
import argparse,gzip,json,subprocess,sys
from pathlib import Path
def main():
 p=argparse.ArgumentParser();p.add_argument('--out',default='replay');p.add_argument('--profile-seconds',type=float,default=120)
 p.add_argument('--quad-seconds',type=float,default=240);p.add_argument('--case-seconds',type=float,default=5);a=p.parse_args()
 R=Path(__file__).resolve().parent;D=Path(a.out).resolve();D.mkdir(exist_ok=True)
 g=json.loads((R/'graph.json').read_text());E={tuple(e) for e in g['edges']};n=g['n']
 p0=R.parent/'2026-12-05-edge-exchanges'/'double_exchange_leads.json.gz'
 H=next(x for x in json.loads(gzip.decompress(p0.read_bytes()))['leads'] if x['id']=='E4')
 assert n==H['n'] and E=={tuple(e) for e in H['edges']} and len(E)==142
 X=D/'profiles';Z=D/'geometry'
 subprocess.run([sys.executable,'saturated_shell_profiles.py','graph.json','shell.json','--out',str(X),'--seconds',str(a.profile_seconds),'--labels-only'],cwd=R,check=True)
 u=json.loads((X/'status.json').read_text());assert u['state']=='finished' and u['labels_only'],u
 if u['unresolved']:
    subprocess.run([sys.executable,'fixed_shell_quads.py','graph.json','shell.json',str(X/'unresolved.json'),'--out',str(Z),'--seconds',str(a.quad_seconds),'--case-seconds',str(a.case_seconds)],cwd=R,check=True)
    v=json.loads((Z/'status.json').read_text())
    assert v['state']=='finished' and v['profile_source_exhaustive'] and v['stats'].get('UNSAT')==u['unresolved']==v['unresolved_input'],v
 print(f'VERIFIED E4 excluded: {u["stats"]["complete_profiles"]:,} label profiles, {u["unresolved"]:,} remaining quadrangulation models')
if __name__=='__main__':main()
