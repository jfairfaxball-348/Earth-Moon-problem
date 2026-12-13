"""Independently verify a strict palette-class refinement using actual old chords."""
import json
from base64 import b85decode
from gzip import decompress
from pathlib import Path
from rotcheck import e,planar_rotation
from paired_classes import allpairs
def replay(d):
 n=d['n'];I=d['inlet'];z,t=d['reserve'];U=d['old_labels'];H=set(map(tuple,d['old_edges']))
 Q=[{tuple(f)for f in p}for p in d['pages']];E=set.union(*Q)
 assert not Q[0]&Q[1] and E==set(map(tuple,d['edges']))
 for p,r in zip(Q,d['rot']):planar_rotation(n,p,r)
 assert all(any(all(u not in f for f in q)for u in I)for q in Q)
 assert all(any(e(u,v)in E for u in I)for v in U+[z,t])
 assert set(U)==set(range(n))-set(I)-{z,t}
 assert H=={e for e in E if set(e)<=set(U)}
 before=d['equal_before'];after=d['after_equal']
 assert len(before)==len(after)==n and before[z]==before[t] and before[I[0]]==before[I[1]]
 assert after[I[0]]==after[I[1]] and all(before[u]!=before[v]for u,v in E-{e(z,t)}) and all(after[u]!=after[v]for u,v in E)
 P=d['parent'];G=set(map(tuple,P['edges']));T=set(map(tuple,P['old_edges']))
 assert E-G==set(map(tuple,d['added'])) and G-E==set(map(tuple,d['released']))
 assert T<=H
 def menu(E,H):return allpairs(U,H,[[u for u in U if e(v,u)not in E]for v in (z,t)])
 X=menu(G,T);Y=menu(E,H);assert len(X)==1884 and len(Y)==d['exact_pairs'] and len(Y-X)==d['new_pairs_from_1884']
 assert len(Y)<len(X)
 q=d['quotient'];J={int(a):b for a,b in q['mapping'].items()};Z=[{tuple(f)for f in p}for p in q['pages']]
 assert q['n']==n-1 and len(set(J.values()))==n-1 and J[I[0]]==J[I[1]]
 assert not Z[0]&Z[1] and set.union(*Z)=={e(J[a],J[b])for a,b in E}
 for p,r in zip(Z,q['rot']):planar_rotation(n-1,p,r)
 c=q['word9'];assert len(c)==n-1 and set(c)==set(range(9))and all(c[u]!=c[v]for u,v in set.union(*Z))
 assert all(e(J[I[0]],v)in set.union(*Z)for v in range(n-1)if v!=J[I[0]])
 print('Verified native Lunar old-chord improvement:',n,len(E),len(X),'to',len(Y),'with',len(Y-X),'introduced pairs')
if __name__=='__main__':
 for d in json.loads(decompress(b85decode(''.join(Path(__file__).with_name('charts.b85').read_text().split())))):replay(d)
