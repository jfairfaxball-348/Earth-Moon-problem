"""Compile the direct checker separately, then verify the complete profile table."""
import argparse,gzip,json,subprocess
from pathlib import Path

def read(p):return json.loads(gzip.decompress(Path(p).read_bytes()) if p.endswith('.gz') else Path(p).read_text())
def main():
    p=argparse.ArgumentParser()
    for k in ('atlas','palette','alternate','receipt','binary'):p.add_argument(k)
    a=p.parse_args();Z=read(a.atlas);c=read(a.palette)['entries'][0]['palette'];P={t['id']:t['palette'] for t in read(a.alternate)}
    E=Z['root']['edges_part1']+Z['root']['edges_part2']
    Q=read(a.receipt);X={(i,n,*s,h,v,w) for i,n,s,h,A in Q for v,w,_,_ in A}
    assert len(X)==sum(len(t[-1]) for t in Q)==110
    L=['163']
    for z in Z['rotations']:
        i=z['id'];p0=P.get(i,c)
        assert set(p0)==set(range(9)) and all(p0[u]!=p0[v] for u,v in E)
        L.append(str(i))
        for F in z['faces']:
            L.append(str(len(F)))
            for f in F:L.append(f"{sum(1<<i for i in {p0[u] for u in f})} {len(f)-3}")
    r=subprocess.run([a.binary],input='\n'.join(L)+'\n',text=True,capture_output=True,check=True)
    Y=[tuple(map(int,w.split())) for w in r.stdout.splitlines()]
    assert set(Y)==X and len(Y)==len(set(Y))
    assert 'final 61614 110 ' in r.stderr
    print(r.stderr,end='');print('all 61614 scopes and all 110 residual profiles independently verified')
if __name__=='__main__':main()
