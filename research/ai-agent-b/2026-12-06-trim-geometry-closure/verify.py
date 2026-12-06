"""Check every named scope and optionally replay exact residual certificates."""
import argparse,collections,gzip,hashlib,itertools as it,json,subprocess,sys,tempfile
from pathlib import Path
from fixed_geometry import run

D=Path(__file__).resolve().parent
H=D.parent/'2026-12-05-open-trim-exchange-frontier'/'two-edge-trim.json'
LOCAL=D.parent/'2026-12-06-trim-local-geometry'
GATE=D.parent/'2026-12-06-separating-disk'

def edge(u,v):return min(u,v),max(u,v)
def main():
 p=argparse.ArgumentParser();p.add_argument('deck',type=Path)
 p.add_argument('--replay',choices=('none','sample','native-all','drat-all'),default='sample')
 p.add_argument('--drat-trim',type=Path);p.add_argument('--secs',type=float,default=10)
 a=p.parse_args()
 S=json.loads((D/'audit.json').read_text());assert S['status']=='complete'
 U=json.loads((GATE/'audit.json').read_text());V=set(U['shore']);W=set(U['ports'])
 G=json.loads(H.read_text());n=G['n'];E=set(map(tuple,G['edges']))
 B={(min(u,v),max(u,v)) for u in V for v in set(range(n))-V-W}
 B|=set(it.combinations(sorted(W),2))-E;assert len(B)==134 and not B&E
 X=json.loads(a.deck.read_text());assert X['n']==n and X['d']==3
 Z=json.loads(gzip.decompress((D/'residual.json.gz').read_bytes()))
 R={q['case']:q for q in Z};assert len(R)==len(Z)==S['remaining_after_two_screens']==2681
 stats=collections.defaultdict(collections.Counter)
 for m,A in X['pairs'].items():
    N=(len(A)+7)//8;raw=(LOCAL/('screen-'+m+'.bin')).read_bytes();assert len(raw)==2*N
    digest=hashlib.sha256()
    for i,q in enumerate(A):
       k=f'{m}:{i}';w=q['weight'];P=q['fills'];F=[set(map(tuple,L)) for L in P]
       assert list(map(len,P))==list(map(int,m)) and not F[0]&F[1]&E
       digest.update(json.dumps([P,w],separators=(',',':')).encode()+b"\n")
       st=stats[m];st['total']+=1;st['labelled_total']+=w
       a0=bool(raw[i//8]&(1<<(i%8)));a1=bool(raw[N+i//8]&(1<<(i%8)))
       assert not(a0 and a1)
       if a0:z='inherited-forbidden-fill'
       elif a1:z='cached-unit-link'
       elif not all(L&B for L in F):z='separating-disk'
       else:
          z='native-full';q0=R.pop(k)
          assert q0['fills']==P and q0['state']=='UNSAT' and q0['orbit_size']==w and q0['rounds']==0
       st[z]+=1;st[z+'_labelled']+=w
    assert digest.hexdigest()==S['case_order_sha256'][m] and st==S['modes'][m]
 assert not R
 print('Exact covering decomposition of all 285408 named scopes and their labelled weights verified.')
 if a.replay=='none':return
 ids=set(S['external_drat_samples'])
 if a.replay=='sample':
    assert len(ids)>=4
    Z=[q for q in Z if q['case'] in ids]
 drat=(a.replay=='drat-all' or a.replay=='sample') and a.drat_trim
 for q in Z:
    F=tuple(tuple(map(tuple,L)) for L in q['fills'])
    with tempfile.TemporaryDirectory() as p0:
       proof=Path(p0)/'proof' if drat else None
       if a.replay=='native-all':
          stat,h,k,_=run(n,E,F,a.secs,'mc','seqcounter',star=True,lex=True,variant='nativedeltalight')
       else:
          stat,h,k,_=run(n,E,F,a.secs,'g4','seqcounter',proof=proof,star=True,lex=True)
       assert stat=='UNSAT' and not h and k==0,(q['case'],stat,k)
       if drat:
          s=subprocess.run([str(a.drat_trim.resolve()),str(proof/'proof.cnf'),str(proof/'proof.drat')],
              capture_output=True,text=True,timeout=30)
          assert s.returncode==0 and 's VERIFIED' in s.stdout+s.stderr,q['case']
 print('Replayed',len(Z),'residual scopes' + (' with external DRAT' if drat else ''))
if __name__=='__main__':main()
