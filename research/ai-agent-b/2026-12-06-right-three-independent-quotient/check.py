"""Check the right-two palette source and run the exact mask audit."""
import argparse,json,subprocess
from pathlib import Path
def main():
    p=argparse.ArgumentParser();p.add_argument('audit',type=Path);a=p.parse_args()
    q=json.loads(Path(__file__).with_name('..').joinpath(
       '2026-12-06-right-two-label-quotient','evidence.json').resolve().read_text())
    old=q['old'];assert old['n']==21 and old['ports']==[0,1]
    E={tuple(sorted((max(0,u-1),max(0,v-1)))) for u,v in old['edges']}
    assert len(E)==98 and all(u<v for u,v in E)
    P=q['palettes'];assert len(P)==69
    assert all(len(c)==20 and set(c)==set(range(9)) and all(c[u]!=c[v] for u,v in E) for c in P)
    assert all(any(c.count(c[u])==1 for c in P) for u in range(20))
    data=str(len(P))+'\n'+'\n'.join(' '.join(map(str,c)) for c in P)+'\n'
    z=subprocess.run([str(a.audit.resolve())],input=data,text=True,capture_output=True,check=True)
    assert z.stdout.strip()=='closed 308603 909586'
    assert z.stderr.splitlines()==['d 9 unique 3510 max 34','d 10 unique 21438 max 45']
    print('Three independent new labels: no three masks cover without a pair covering first.')
if __name__=='__main__':main()
