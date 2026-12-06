"""Recreate the literal old sockets and run the exhaustive staircase audit."""
from itertools import combinations
from pathlib import Path
import argparse,json,subprocess

def faces(R):
    D={(u,v) for u,B in enumerate(R) for v in B};F=[]
    while D:
        e=a=min(D);z=[]
        while e in D:
            u,v=e;D.remove(e);z.append(u);X=R[v];e=(v,X[(X.index(u)+1)%len(X)])
        assert e==a and len(z)>=3 and len(set(z))==len(z)
        F.append(z)
    return F

def colours(n,E):
    def ed(u,v):return tuple(sorted((u,v)))
    V=sorted(range(n),key=lambda u:(-sum(u in e for e in E),u));A=[-1]*n;P=[]
    def gen(i,h):
        if i==n:P.append(tuple(A));return
        u=V[i];ban={A[v] for v in V[:i] if ed(u,v) in E}
        for j in range(min(h+1,9)):
            if j not in ban:A[u]=j;gen(i+1,max(h,j+1))
    gen(0,0);return P

def main():
    a=argparse.ArgumentParser();a.add_argument('audit',type=Path);z=a.parse_args()
    q=json.loads((Path(__file__).resolve().parent.parent/'2026-12-06-eleven-label-nine-critical-control'/'control.json').read_text())
    E={tuple(e) for p in (1,2) for e in q[f'edges_part{p}']};assert q['n']==11 and len(E)==50
    C=colours(11,E);assert len(C)==5 and all(set(c)==set(range(9)) for c in C)
    F=list(map(faces,q['rotations']))
    assert all(sorted(map(len,W))==[3]*15+[5] for W in F)
    L=[str(len(C)),*(' '.join(map(str,p)) for p in C)]
    for U in F:L.extend([f'{len(U)} {len(U)}',*(str(len(w))+' '+' '.join(map(str,w)) for w in U+U)])
    s=subprocess.run([str(z.audit.resolve()),'600'],input='\n'.join(L)+'\n',text=True,capture_output=True,check=True)
    assert s.stdout.strip()=='closed 65536 511 44317975 0'
    print('Verified 65,536 face-socket pairs, 511 residual envelopes, 44,317,975 staircase pairs.')
if __name__=='__main__':main()
