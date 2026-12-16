"""Rebuild both necessary dart models and replay checked case exclusions."""
import argparse,base64,hashlib,importlib.util,json,sys
from pathlib import Path
from shore import add
ROOT=Path(__file__).resolve().parent

def imp(path,name):
    s=importlib.util.spec_from_file_location(name,path)
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

def build(d,record,first,old):
    py=imp(first/'model.py','base')
    local=imp(old/'cyclic-order.py','local')
    E=sorted(map(tuple,d['edges']))
    assert hashlib.sha256(json.dumps(E,separators=(',',':')).encode()).hexdigest()=='5df9d71becc90ffde9c4afb9ff902993f1f5ccd55295a9491b75b17b07b7e6b5'
    mask=record['mask']
    P=py.P.replay(d,record)
    n,C=py.cnf(d,record,py.read(first/'core.json'))
    T=py.build(24,E,set(),60)
    n,L=local.extend(E,T['faces'],T['J'],T['I'],n)
    C+=L
    _,Q=py.P.state(d,mask)
    n,L,_=local.connect_pinned(E,T['J'],Q[1],n)
    C+=L
    pins={q[0]for q in C if len(q)==1 and q[0]>0}
    assert {T['J'][e]for e in P[1]}<=pins
    n,L=add(d,mask,n,pins);C+=L
    return n,C

def dimacs(n,C):
    return f'p cnf {n} {len(C)}\n'+''.join(' '.join(map(str,L))+' 0\n' for L in C)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('group',type=Path);p.add_argument('packet1494',type=Path)
    p.add_argument('packet1498',type=Path);p.add_argument('--cnf',type=Path)
    a=p.parse_args();sys.path.insert(0,str(a.packet1494.resolve()))
    d=json.loads(a.group.read_text());r=imp(a.packet1498/'replay264256.py','rup')
    cases=json.loads((ROOT/'cases.json').read_text());masks=[]
    for q in cases:
        mask=q['record']['mask'];assert mask not in masks;masks.append(mask)
        n,C=build(d,q['record'],a.packet1494,a.packet1498)
        z=dimacs(n,C);assert hashlib.sha256(z.encode()).hexdigest()==q['cnf_sha256']
        if a.cnf:(a.cnf/f'dual-{mask}.cnf').write_text(z)
        U=q['used'];assert U==sorted(set(U)) and all(0<=i<len(C)for i in U)
        proof=list(r.trace(q['rup']));assert len(proof)==q['lines'] and not proof[-1]
        s=r.RUP([C[i]for i in U],n)
        for i,L in enumerate(proof,1):
            assert all(0<abs(x)<=n for x in L) and (bool(L) or i==len(proof))
            assert s.bad(L),(mask,i)
            s.add(L)
        print(f'VERIFIED {mask}: {len(C)} base clauses, {len(U)} used, {len(proof)} pure RUP additions')
