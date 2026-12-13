"""Verify every planar-ownership cut and check the independently replayable DRAT."""
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
from subprocess import run
import argparse,gzip,json
from lanes import clauses,edge

def proper(word,n,F,k):
    assert len(word)==n and all(0<=a<k for a in word)
    assert all(word[a]!=word[b]for a,b in F)

def verify(directory,checker):
    bare=json.loads((directory/'cores.json').read_text())['rows']
    targets=[set(map(tuple,R['edges']))for R in bare]
    for name in ('bare-two-gap-0','bare-two-gap-1','anchored-gap-0'):
        with gzip.open(directory/f'{name}.json.gz','rt')as s:r=json.load(s)
        n=r['n'];assert n==33
        F={tuple(e)for e in r['edges']}
        assert len(F)==len(r['edges']) and all(0<=a<b<n for a,b in F)
        proper(r['word10'],n,F,10)
        if name.startswith('bare'):
            assert F in targets
        else:
            e=tuple(r['removed']);a,b=e;assert a==12 and 30<=b<=32
            Q={tuple(p)for p in r['cross']};assert Q=={edge(u,b)for u in (0,3,4,9)}
            assert all(edge(12,u) in F for u in set(range(12))-{0,3,4,9})
            bare_full=(F-Q)|{e};assert bare_full in targets
            proper(r['bare_drop_word9'],n,bare_full-{e},9)
        number={e:i+1 for i,e in enumerate(sorted(F))}
        cnf=[]
        for q,tag in r['cuts']:
            assert len(set(q))==len(q)
            assert tuple(sorted(q))in clauses(number,tag),(q,tag)
            cnf.append(q)
        base=f'p cnf {len(number)} {len(cnf)}\n'+'\n'.join(' '.join(map(str,U))+' 0'for U in cnf)+'\n'
        assert sha256(base.encode()).hexdigest()==r['cnf_sha256']
        with TemporaryDirectory()as s:
            C=Path(s)/'check.cnf';D=Path(s)/'check.drat'
            C.write_text(base);D.write_text('\n'.join(r['drat'])+'\n')
            p=run([checker,str(C),str(D)],capture_output=True,text=True,timeout=150)
            assert p.returncode==0 and 's VERIFIED'in p.stdout,(p.stdout,p.stderr)
        print(name,n,len(F),'cut derivations checked and DRAT VERIFIED')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--drat-trim',default='drat-trim')
    a=p.parse_args();verify(Path(__file__).resolve().parent,a.drat_trim)
