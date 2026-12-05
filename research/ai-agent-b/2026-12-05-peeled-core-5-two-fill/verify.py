"""Replay the labelled two-fill proof for a marked-capacity graph."""
import argparse,collections,gzip,itertools as it,json,subprocess
from pathlib import Path
from layer_solver import run
from orbit_audit import verify_orbits

def check_capacity(n,E,h):
    c=h['ten_certificate'];M=h['markers'];C=h['mark_capacities'];q=h['alpha_upper']
    assert len(c)==n and all(0<=k<10 for k in c) and all(c[u]!=c[v] for u,v in E)
    assert len(M)==len(C) and set(it.combinations(sorted(M),2))<=E
    N=[((1<<n)-1)^(1<<u) for u in range(n)]
    for u,v in E:N[u]^=1<<v;N[v]^=1<<u
    def has_set(B,k):
        if k==0:return True
        while B.bit_count()>=k:
            b=B&-B;B^=b
            if has_set(B&N[b.bit_length()-1],k-1):return True
        return False
    assert not has_set((1<<n)-1,q+1)
    assert all(0<s<=q and not has_set(N[v],s) for v,s in zip(M,C))
    assert 9*q-sum(q-s for s in C)<n

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--audit-only',action='store_true')
    p.add_argument('--mode',choices=['02','11'])
    p.add_argument('--start',type=int,default=0);p.add_argument('--limit',type=int)
    p.add_argument('--seconds',type=float,default=14)
    p.add_argument('--drat-trim');p.add_argument('--proof-out',default='proof-replay')
    a=p.parse_args();d=Path(__file__).resolve().parent
    j=json.loads(gzip.decompress((d/'evidence.json.gz').read_bytes()))
    h=j['graph'];n=h['n'];E={tuple(e) for e in h['edges']}
    assert n in (32,38) and len(E)==6*n-14==len(h['edges'])
    assert all(0<=u<v<n for u,v in E)
    check_capacity(n,E,h)
    X,Y=j['distinct'],j['equal_missing']
    verify_orbits(n,E,j['generators'],X,Y)
    queue={}
    for m,W in [('02',X),('11',X+Y)]:
        for i,z in enumerate(W):
            u,v=map(tuple,z['pair']);pin=((),(u,v)) if m=='02' else ((u,),(v,))
            queue[f'{m}:{i}']=pin
    O=j['case_receipts']
    assert set(O)==set(queue) and all(x in j['encoding_codes'] for x in O.values())
    print(f'CHECKED: exact chromatic number ten, and {len(queue)} required distinct orbit scopes',flush=True)
    if a.drat_trim:
        D=Path(a.proof_out);D.mkdir(exist_ok=True)
        cmd=Path(a.drat_trim).resolve()
        for c in j['sample_proofs']:
            out=D/c.replace(':','-')
            st,_,r,_=run(n,E,queue[c],a.seconds,'g4','seqcounter',proof=out,star=True,lex=True)
            if st!='UNSAT' or r!=0:raise SystemExit(f'{c} did not yield a static ordinary-CNF proof')
            z=subprocess.run([str(cmd),str(out/'proof.cnf'),str(out/'proof.drat')],capture_output=True,text=True,timeout=90)
            assert z.returncode==0 and 's VERIFIED' in z.stdout+z.stderr,c
            print('EXTERNAL DRAT VERIFIED',c,flush=True)
    if a.audit_only:return
    A=[(c,P) for c,P in queue.items() if a.mode is None or c.startswith(a.mode+':')]
    Z=A[a.start:] if a.limit is None else A[a.start:a.start+a.limit]
    if not Z:raise SystemExit('empty selection')
    for i,(c,P) in enumerate(Z,1):
        st,_,_,_=run(n,E,P,a.seconds,'g4','seqcounter',star=True,lex=True)
        if st!='UNSAT':raise SystemExit(f'{c}: {st}. Geometry is not verified by this run.')
        if i%200==0:print(f'{i}/{len(Z)} checked',flush=True)
    if len(Z)==len(queue):
        print('VERIFIED: no labelled biplanar split',flush=True)
    else:print(f'VERIFIED SCOPED CASES ONLY: {len(Z)} of {len(queue)}',flush=True)
if __name__=='__main__':main()
