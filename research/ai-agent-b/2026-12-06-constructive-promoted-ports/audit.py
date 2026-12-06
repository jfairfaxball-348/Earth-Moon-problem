"""Measure which per-tile OR choices can coexist in a literal carrier."""
import argparse,collections,gzip,itertools,json
from pathlib import Path
from pysat.solvers import Solver
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'2026-12-06-alternating-page-forest-carriers'))
from compose import DSU,tile,port_patterns,edge

def main():
    p=argparse.ArgumentParser();p.add_argument('assembly',type=Path);p.add_argument('--out',required=True,type=Path);p.add_argument('--scan-promotions',action='store_true')
    a=p.parse_args();z=json.loads(gzip.decompress(a.assembly.read_bytes()) if a.assembly.suffix=='.gz' else a.assembly.read_bytes())
    m=z['graft'];root=a.assembly.parent;R={}
    for f in m['tiles']:
        if f in R:continue
        if 'bank' in f:ports=(5,0,1,2,3,4)
        elif 'compact' in f:ports=(0,10,11,2,3)
        elif 'weighted' in f:ports=(2,8,25,32)
        else:raise ValueError(f)
        q=Path(f);q=q if q.exists() else root/q
        R[f]=tile(str(q),ports)
    n0=sum(R[f]['n'] for f in m['tiles']);D=DSU(n0)
    for u,v in m['vertex_identifications']:assert D.link(u,v)
    w={u:i for i,u in enumerate(sorted({D.find(v) for v in range(n0)}))}
    M=[w[D.find(u)] for u in range(n0)];assert len(w)==z['n']
    W=[];orbits=[]
    for i,f in enumerate(m['tiles']):
        g=R[f];base=m['shifts'][i];ports=list(g['ports'])
        other={old for j,old,new in m.get('promotions',[]) if j==i}
        if other-set(ports):
            q=Path(f);q=q if q.exists() else root/q
            ports.extend(sorted(other-set(ports)));g=tile(str(q),tuple(ports))
        P=tuple(M[base+u] for u in ports);assert len(set(P))==len(P)
        W.append((g,P))
        if 'compact' in f and 'bank' not in f:orbits.append((i,*P[:3]))
    E={};X={u:i for i,u in enumerate(sorted({v for g,P in W for v in P}))}
    n=len(X);C=lambda u,c:1+X[u]*9+c
    F=[]
    for u in X:
        L=[C(u,c) for c in range(9)];F.append(L);F.extend([-a,-b] for a,b in itertools.combinations(L,2))
    def eq(a,b):
        q=edge(a,b)
        if q in E:return E[q]
        e=E[q]=n*9+len(E)+1
        for j in range(9):
            x,y=C(a,j),C(b,j)
            F.extend([[-e,-x,y],[-e,x,-y],[e,-x,-y]])
        return e
    for g,P in W:
        for Q in port_patterns(len(P)):
            if Q in g['projection']:continue
            F.append([(-1 if Q[i]==Q[j] else 1)*eq(P[i],P[j]) for i,j in itertools.combinations(range(len(P)),2)])
    for e,j in z['new_edges']:F.append([-eq(*e)])
    B=[eq(u,v) for i,u,v,k in orbits]
    counts=collections.Counter();rows=[];strict=[]
    E0={tuple(e) for j in (1,2) for e in z[f'edges_part{j}']}
    promo={i for i,u,v in m.get('promotions',[])}
    with Solver(name='cadical195',bootstrap_with=F) as s:
        assert s.solve()
        for i,j in itertools.combinations(range(len(B)),2):
            A=set(orbits[i][1:]);Q=set(orbits[j][1:]);patterns=[]
            for l,r in itertools.product((False,True),repeat=2):
                if s.solve(assumptions=[B[i]*(1 if l else -1),B[j]*(1 if r else -1)]):patterns.append((int(l),int(r)))
            counts[len(patterns)]+=1
            flexible=(len({a for a,b in patterns})==2 and len({b for a,b in patterns})==2)
            if flexible and len(patterns)<4:
                rows.append(dict(left=orbits[i],right=orbits[j],shared_ports=len(A&Q),patterns=patterns))
        if a.scan_promotions:
            for i in sorted(promo):
                g,P=W[i];tested=0;unmatched=[]
                U={(j,k) for j,k in itertools.combinations(range(len(P)),2) if edge(P[j],P[k]) in E0}
                for A in g['projection']:
                    if any(A[j]==A[k] for j,k in U):continue
                    tested+=1
                    if not s.solve(assumptions=[C(v,c) for v,c in zip(P,A)]):
                        unmatched.append(A)
                if unmatched:strict.append(dict(tile=i,ports=P,locally_feasible=tested,absent=unmatched))
    Q=dict(or_tiles=len(orbits),joint_pair_counts=counts,genuine_joint_couplings=rows,promoted_nonlocal_restrictions=strict)
    a.out.write_text(json.dumps(Q));print(Q,flush=True)
if __name__=='__main__':main()
