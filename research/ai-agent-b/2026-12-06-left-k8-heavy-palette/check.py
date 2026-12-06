"""Verify all shared old palettes, then replay the three finite reductions."""
import argparse,gzip,json,subprocess
from pathlib import Path
def main():
    a=argparse.ArgumentParser()
    for n in ('isolated','signatures','hitting'):a.add_argument(n,type=Path)
    z=a.parse_args();base=Path(__file__).resolve().parent.parent
    r=json.loads((base/'2026-12-06-six-label-unexposed-left'/'evidence.json').read_text())['root']
    assert r['n']==19 and r['ports']==[7,8] and r['old_labels']==list(range(19))
    E={tuple(e) for e in r['edges']};assert len(E)==95
    P=gzip.open(base/'2026-12-06-left-two-page-triangle-reduction'/'palettes.txt.gz','rt').read()
    C=[tuple(map(int,s.split())) for s in P.splitlines()]
    assert len(C)==len(set(C))==87000
    assert all(len(c)==19 and set(c)==set(range(9)) and c[7]!=c[8] and all(c[u]!=c[v] for u,v in E) for c in C)
    assert all(any(c.count(c[u])==1 for c in C) for u in range(19))
    D=f'{len(C)}\n'+P.rstrip()+'\n'
    def run(path,text):
        return subprocess.run([str(path.resolve())],input=text,text=True,capture_output=True,check=True)
    x=run(z.isolated,D);assert len(x.stdout.splitlines())==4602
    y=run(z.signatures,D+x.stdout);assert len(y.stdout.splitlines())==13862
    W=str(len(E))+'\n'+'\n'.join(f'{u} {v}' for u,v in sorted(E))+'\n'
    r=run(z.hitting,D+W+y.stdout)
    assert not r.stdout and r.stderr.strip()=='groups 13862 closed 13862 abstract 0 nodes 96220'
    print('All 13,862 paired-colour signature groups ruled out.')
if __name__=='__main__':main()
