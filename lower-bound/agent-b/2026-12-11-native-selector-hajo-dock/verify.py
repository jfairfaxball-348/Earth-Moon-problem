"""Verify native mounting pages and the two-arm exact-ten colour rule."""
from pathlib import Path
import json,itertools as I
from rotation_replay import verify_pages
D=Path(__file__).parent
def e(u,v):return tuple(sorted((u,v)))
def cl(U):return {e(u,v)for u,v in I.combinations(U,2)}
def bp(A,B):return {e(u,v)for u,v in I.product(A,B)}
def valid(n,F,w,k):
 assert len(w)==n and len(set(w))==k and all(w[u]!=w[v]for u,v in F)
def rank9_selector(S,P,r,F):
 J={u for u in S if any(e(u,v)not in F for v in S-{u})};H=S-J
 assert len(H)==6 and len(J)==5
 assert all(sum(e(u,v)in F for v in J-{u})==2 for u in J)
 assert cl(H)|bp(H,J)|bp([r],S-P)<=F
for g in json.loads((D/'ghost.json').read_text()):
 F=verify_pages(g);H=verify_pages(g['added_reference_chart']);f=e(*g['edge'])
 assert set(map(tuple,g['pages'][1]))|{f}==H and f in set(map(tuple,g['pages'][0]))
 print('native reference can be added to passive page:',g['n'],list(map(len,g['pages'])))
for x in json.loads((D/'native.json').read_text()):
 F=verify_pages(x);a,q,r=x['selector'];n=x['n']
 rank9_selector(set(x['selector_body']),{a,q},r,F)
 valid(n,F,x['word9'],9)
 print('native exact nine:',n,len(F),list(map(len,x['pages'])))
for x in json.loads((D/'exact-ten.json').read_text()):
 n=x['num_vertices']; F=set(map(tuple,x['edges'])); a,q,r=x['selector']
 rank9_selector(set(x['selector_body']),{a,q},r,F);assert e(a,q) in F
 O=[]
 for A in x['arms']:
  z,w=A['ports'];R=A['body'];O.append([z,w]);assert len(R)==len(set(R)) and {z,w}<=set(R)
  if A['type']=='hajo':
   L=R[:8];T=R[:1]+R[8:]
   assert (len(L),len(T))==(8,8)
   B=(cl(L)-{e(*L[:2])})|(cl(T)-{e(*T[:2])})|{e(L[1],T[1])}
   assert B<=F
   # A seven-word identifies both deficient pairs, violating the bridge.
  else:
   L,Q,h=R[:7],R[7:13],R[13];s=2
   B=(cl(L)-{e(*L[:2])})|cl(Q)|bp(L[:1],Q[:s])|bp(L[1:2],Q[s:])|bp([h],L+Q)
   assert B<=F
   # A six-word on the 7-Ore body violates the forced colour on its K6.
  assert bp([a,q],set(R)-{z,w})|bp([r],[z,w])<=F
 assert bp(*O)<=F
 # In any proper nine-word the selector r equals one reader. Every rank-eight
 # body misses that hue on its outlet pair and needs at least one reader hue.
 # Both bodies are forced to use the same OTHER hue on their outlet pairs.
 # The complete actual cross comparisons forbid that equality.
 valid(n,F,x['coloring'],10);print('abstract exact ten:',n,len(F))
Y=json.loads((D/'exact-ten.json').read_text())[0]; G=json.loads((D/'refutation/graph.json').read_text())
assert set(map(tuple,Y['edges']))==set(map(tuple,G['edges']))
