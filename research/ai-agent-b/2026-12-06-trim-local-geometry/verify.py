"""Rebuild the complete local screen for the explicit 177-edge trim."""
import argparse,base64,collections,gzip,hashlib,json,random,sys
from pathlib import Path
from cached_star_gate import CachedStarGate

D=Path(__file__).resolve().parent
SRC=D.parent/'2026-12-05-open-trim-exchange-frontier'

def packed(bits,n):
    b=bytearray((n+7)//8)
    for j in bits:b[j//8]|=1<<(j%8)
    return bytes(b)

def main():
    P=argparse.ArgumentParser()
    P.add_argument('deck',type=Path)
    P.add_argument('--sample',type=int,help='deterministic samples per mode; full replay is the default')
    a=P.parse_args()
    H=json.loads((SRC/'two-edge-trim.json').read_text())
    n=H['n'];E={tuple(e) for e in H['edges']};assert n==32 and len(E)==177
    R=json.loads((D/'audit.json').read_text())
    A=json.loads(a.deck.read_text());assert A['n']==32 and A['d']==3
    assert {m:len(v) for m,v in A['pairs'].items()}=={'03':72101,'12':213307}
    B0=json.loads((SRC/'inherited-fill-bans.json').read_text())[0]
    assert B0['graph']=='two-edge-trim.json'
    G=hashlib.sha256(json.dumps([n,sorted(E)],separators=(',',':')).encode()).hexdigest()
    assert G==B0['graph_sha256']==R['graph_sha256']
    B={tuple(e) for e in B0['blocked_edges']};assert len(B)==8 and not (B&E)
    S=CachedStarGate(n,E);r=random.Random(202612060013)
    for m,W in A['pairs'].items():
       stats=collections.Counter();blocked=[];patched=[];weights=0;chosen=None
       if a.sample:
          chosen=set(r.sample(range(len(W)),min(len(W),a.sample)))
       root=hashlib.sha256(); raw=(D/('screen-'+m+'.bin')).read_bytes()
       assert hashlib.sha256(raw).hexdigest()==R['modes'][m]['screen_sha256']
       N=(len(W)+7)//8;assert len(raw)==2*N
       for i,p in enumerate(W):
          w=p['weight'];F=tuple(tuple(map(tuple,T)) for T in p['fills']);X,Y=map(set,F)
          assert list(map(len,F))==list(map(int,m)) and not (X&Y&E)
          root.update(json.dumps([F,w],separators=(',',':')).encode()+b"\n")
          weights+=w
          if chosen is not None and i not in chosen:continue
          isblocked=bool((X|Y)&B)
          bad=bool(S.proof(F)) if not isblocked else False
          assert isblocked==bool(raw[i//8]&(1<<(i%8))),(m,i,'blocked')
          assert bad==bool(raw[N+i//8]&(1<<(i%8))),(m,i,'local')
          if isblocked:blocked.append(i)
          if bad:patched.append(i)
          if isblocked or bad:stats['labelled_excluded']+=w
       assert root.hexdigest()==R['modes'][m]['case_order_sha256']
       assert weights==R['modes'][m]['labelled_total']
       if chosen is None:
          assert packed(blocked,len(W))+packed(patched,len(W))==raw
          q=R['modes'][m]
          assert (len(blocked),len(patched),stats['labelled_excluded'])==(q['inherited'],q['local_links'],q['labelled_excluded'])
       print(m, 'verified', len(W) if chosen is None else len(chosen),'scopes;',len(blocked),'inherited and',len(patched),'local exclusions')
    print('No inference about unexcluded scopes.')
if __name__=='__main__':main()
