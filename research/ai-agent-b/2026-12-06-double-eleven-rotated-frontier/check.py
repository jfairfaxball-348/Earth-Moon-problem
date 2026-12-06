"""Check every stored embedding and optionally replay one or all completed socket scopes."""
from importlib.util import spec_from_file_location,module_from_spec
from pathlib import Path
import argparse,gzip,json,subprocess

base=Path(__file__).resolve().parent.parent
def get(name,path):
    spec=spec_from_file_location(name,base/path)
    m=module_from_spec(spec);spec.loader.exec_module(m);return m

def main():
    p=argparse.ArgumentParser();p.add_argument('audit',nargs='?',type=Path);p.add_argument('--case',type=int);a=p.parse_args()
    r=get('rotation','2026-12-06-compact-nine-colour-control/check.py')
    c=get('socket','2026-12-06-double-compact-annular/check.py')
    q=json.loads(gzip.decompress(Path(__file__).with_name('rotated-drawings.json.gz').read_bytes()))
    old=json.loads((base/'2026-12-06-eleven-label-nine-critical-control'/'control.json').read_text())
    E={tuple(e) for k in (1,2) for e in old[f'edges_part{k}']}
    for x in q['drawings']:
        W=[{tuple(e) for e in x[f'edges_part{k}']} for k in (1,2)]
        assert W[0]|W[1]==E and not W[0]&W[1]
        for i in (0,1):
            assert c.faces(x['rotations'][i])==x['faces'][i]
            r.page(11,W[i],x['rotations'][i])
    cases=q['scopes'];C=[z for z in cases if z['state']=='closed']
    assert len(cases)==34 and len(C)==30 and len(q['drawings'])==36
    assert [sum(z['counts'][i] for z in C) for i in range(4)]==[1960451,9841,896727775,0]
    print('Verified 36 literal drawings and the scope ledger.',flush=True)
    if not a.audit:return
    P=c.colours(11,E);assert len(P)==5
    Q=C if a.case is None else [C[a.case]]
    for z in Q:
        i,j,h=(z[t] for t in ('left','right','flip'));x,y=q['drawings'][i],q['drawings'][j]
        R=[str(len(P)),*(' '.join(map(str,p))for p in P)]
        for k in (0,1):
            A,B=x['faces'][k],y['faces'][k^h]
            R.extend([f'{len(A)} {len(B)}',*(str(len(w))+' '+' '.join(map(str,w)) for w in A+B)])
        s=subprocess.run([str(a.audit.resolve()),'600'],input='\n'.join(R)+'\n',text=True,capture_output=True,check=True)
        assert s.stdout.strip()=='closed '+' '.join(map(str,z['counts']))
        print('Replayed',i,j,h,z['counts'],flush=True)
if __name__=='__main__':main()
