"""Check labelled orbit coverage and every necessary geometry model."""
from __future__ import annotations
import argparse,collections,gzip,itertools as it,json,time
from pathlib import Path
from layer_solver import run,edge

def verify_group(n,E,P):
    V=list(range(n))
    assert P
    for f in P:
        assert sorted(f)==V
        assert {edge(f[u],f[v]) for u,v in E}==E

def verify_orbits(n,E,P,ds,eq):
    verify_group(n,E,P)
    pairs=list(it.combinations(range(n),2));ids={e:i for i,e in enumerate(pairs)}
    N=len(pairs);A=[[ids[edge(f[u],f[v])] for u,v in pairs] for f in P]
    W=set(it.combinations(range(N),2))
    for x in ds:
        a,b=sorted(ids[tuple(e)] for e in x['pair'])
        assert a<b and (a,b) in W
        S={(a,b)};Q=[(a,b)]
        for i,j in Q:
            for f in A:
                u,v=edge(f[i],f[j])
                if (u,v) not in S:S.add((u,v));Q.append((u,v))
        assert S<=W and len(S)==x['orbit_size']
        W-=S
    assert not W
    W={i for i,e in enumerate(pairs) if e not in E}
    for x in eq:
        a,b=[ids[tuple(e)] for e in x['pair']]
        assert a==b and a in W
        S={a};Q=[a]
        for i in Q:
            for f in A:
                u=f[i]
                if u not in S:S.add(u);Q.append(u)
        assert S<=W and len(S)==x['orbit_size']
        W-=S
    assert not W

def main():
    p=argparse.ArgumentParser();p.add_argument('evidence')
    p.add_argument('--case-seconds',type=float,default=10);p.add_argument('--only',choices=['K0','K5'])
    p.add_argument('--from-case',type=int,default=0);p.add_argument('--limit',type=int)
    p.add_argument('--no-lex',action='store_true');a=p.parse_args()
    h=json.loads(gzip.decompress(Path(a.evidence).read_bytes()))
    before=time.monotonic()
    for z in h['graphs']:
        if a.only and z['id']!=a.only:continue
        n=z['n'];E={tuple(e) for e in z['edges']}
        c=z['ten_certificate']
        assert len(c)==n and all(0<=x<10 for x in c) and all(c[u]!=c[v] for u,v in E)
        assert len(E)==6*n-14
        O=z['distinct'];Q=z['equal_missing']
        verify_orbits(n,E,z['permutations'],O,Q)
        D=[]
        for mode in ('02','11'):
            for i,v in enumerate(O if mode=='02' else O+Q):
                u,w=map(tuple,v['pair']);q=((),(u,w)) if mode=='02' else ((u,),(w,))
                D.append((mode,i,q))
        start=a.from_case;stop=(len(D) if a.limit is None else min(len(D),start+a.limit))
        assert 0<=start<=stop<=len(D)
        for j,(mode,i,pin) in enumerate(D[start:stop],start):
            status,_,rounds,_=run(n,E,pin,a.case_seconds,'g4','seqcounter',star=True,lex=not a.no_lex)
            if status!='UNSAT':
                raise SystemExit(f'{z["id"]}, case {j} ({mode}/{i}): {status}; not a certificate')
            if (j-start+1)%100==0:
                print(f'{z["id"]}: {j-start+1} of {stop-start} cases checked',flush=True)
        if start==0 and stop==len(D):
            print(f'VERIFIED: {z["id"]} has no biplanar split; all {len(D)} fill cases infeasible',flush=True)
        else:
            print(f'VERIFIED SCOPED CASES ONLY: {z["id"]} positions [{start}, {stop})',flush=True)
    print(f'{time.monotonic()-before:.1f} seconds',flush=True)
if __name__=='__main__':main()
