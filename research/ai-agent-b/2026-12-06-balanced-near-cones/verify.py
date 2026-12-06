#!/usr/bin/env python3
"""Rebuild scope CNFs from literal geometry and independently replay DRAT."""
import argparse,base64,gzip,hashlib,json,subprocess,tempfile
from pathlib import Path
import networkx as nx
from pysat.card import CardEnc,EncType
from pysat.solvers import Solver

def claim(x,y,cap):
    n=x['n'];N=n+1;limit=3*N-6
    P=[set(map(tuple,x[f'edges_part{j}'])) for j in (1,2)]
    old=P[0]|P[1]; e=tuple(y['deleted'])
    assert n==41 and len(old)==197 and not P[0]&P[1] and e in old
    assert all(0<=a<b<n for a,b in old)
    def planar(E):
        G=nx.Graph();G.add_nodes_from(range(N));G.add_edges_from(E)
        return nx.check_planarity(G)[0]
    assert all(planar(W) for W in P)
    col=x['colouring9'];assert len(col)==n and set(col)==set(range(9))
    assert all(col[a]!=col[b] for a,b in old)
    E=old-{e};U=sorted(E|{(v,n) for v in range(n)});I={e:i+1 for i,e in enumerate(U)}
    C=[];top=len(U)
    def card(l,b,low=False):
        nonlocal top
        if low and b>len(l):C.append([]);return
        if not low and b>=len(l):return
        K=(CardEnc.atleast if low else CardEnc.atmost)(lits=l,bound=b,top_id=top,encoding=EncType.seqcounter)
        top=max(top,K.nv);C.extend(K.clauses)
    for sign in (1,-1):card([sign*i for i in I.values()],limit)
    card([(-I[z] if z in P[0] else I[z]) for z in sorted(E)],cap)
    floor=3-(2*limit-len(U))
    for v in range(N):
        for sign in (1,-1):card([sign*i for z,i in I.items() if v in z],floor,True)
    # Deleting a vertex shows its page degree is at least 3 minus total slack.
    buf=base64.b64decode(y['cuts'],validate=True);off=0;count=0
    while off<len(buf):
        j,k=buf[off:off+2];ix=buf[off+2:off+2+k];off+=k+2
        assert j in (0,1) and len(ix)==k and len(set(ix))==k and max(ix)<len(U)
        assert not planar([U[i] for i in ix])
        C.append(sorted((i+1 if j else -i-1) for i in ix));count+=1
    assert count==y['ncuts']
    payload=('p cnf %d %d\n'%(top,len(C))+''.join(' '.join(map(str,x))+' 0\n' for x in C)).encode()
    assert hashlib.sha256(payload).hexdigest()==y['cnf_sha256']
    return payload,C

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--drat-trim',type=Path,required=True)
    p.add_argument('--evidence',type=Path,default=Path(__file__).with_name('evidence.json.gz'))
    p.add_argument('--one',type=int);a=p.parse_args()
    d=json.loads(gzip.decompress(a.evidence.read_bytes()))
    units=[(r['root'],tuple(r['deleted'])) for r in d['scopes']]
    assert len(d['roots'])==8 and len(units)==len(set(units))==24 and d['cap']==2
    assert all(sum(u[0]==k for u in units)==3 for k in d['roots'])
    with tempfile.TemporaryDirectory() as q:
      cnf=Path(q)/'scope.cnf';drat=Path(q)/'scope.drat'
      for i,y in enumerate(d['scopes']):
        if a.one is not None and i!=a.one:continue
        X,C=claim(d['roots'][y['root']],y,d['cap']);cnf.write_bytes(X)
        with Solver(name='g4',bootstrap_with=C,with_proof=True) as s:
          assert s.solve() is False
          proof=s.get_proof()
        if not proof or proof[-1].strip()!='0':proof.append('0')
        drat.write_text('\n'.join(proof)+'\n')
        r=subprocess.run([str(a.drat_trim.resolve()),str(cnf),str(drat)],capture_output=True,text=True,timeout=90)
        assert 's VERIFIED' in r.stdout+r.stderr, r.stdout+r.stderr
        print(i,y['root'],y['deleted'],y['ncuts'],'s VERIFIED',flush=True)

if __name__=='__main__':main()
