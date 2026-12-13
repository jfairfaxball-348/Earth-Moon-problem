"""A native four-rainbow frame, and a separate exact-ten target."""
from pathlib import Path
from itertools import product,combinations
import json
from base64 import b85decode
from gzip import decompress
from rotcheck import e,planar_rotation
P=Path(__file__).resolve().parent
def K(S):return set(combinations(sorted(S),2))
def word(w,n,E,k):
 assert len(w)==n and set(w)==set(range(k))and all(w[u]!=w[v]for u,v in E)
def frame(d):
 E=set(map(tuple,d['edges']));n=d['n'];Q=[set(map(tuple,p))for p in d['pages']]
 assert n==15 and len(E)==74 and not Q[0]&Q[1]and E==set.union(*Q)
 for q,r in zip(Q,d['rot']):planar_rotation(n,q,r)
 cl=set(d['clique']);pent=set(range(11))-cl;U,V=map(set,d['guard_pairs']);A,B=map(set,d['supports'])
 assert cl==set(range(5,11))and pent==set(range(5))
 J=K(cl)|{e(u,v)for u,v in product(cl,pent)}|{e(i,(i+1)%5)for i in range(5)}
 assert set(map(tuple,d['body']))==J
 assert not A&B and A|B==set(range(11))and sorted(U|V)==list(range(11,15))and len(U)==len(V)==2
 assert E==J|K(U)|K(V)|{e(a,u)for a,u in product(A,U)}|{e(b,v)for b,v in product(B,V)}
 # J has rank nine: the six clique colours are forbidden on C5,
 # which requires three. Thus no a in U and b in V can coincide:
 # each old site sees at least one of the selected marks.
 W=d['word9'];word(W,n,E,9);assert len({W[u]for u in U|V})==4
 h=tuple(d['held']);assert h in K(U);before=d['before'];word(before,n,E-{h},9);assert before[h[0]]==before[h[1]]
 print('Native exact-nine 15/74 four-rainbow reserve')
 return E,U|V
def target(d):
 E,T=frame(d['frame']);F=set(map(tuple,d['edges']));V=set(d['new_clique']);n=d['n']
 assert n==21 and len(F)==113 and V==set(range(15,21))and set(d['rainbow'])==T|V
 assert F==E|K(V)|{e(a,b)for a,b in product(T,V)}
 # If a nine-word existed the old four marks would be different,
 # and the six new mutually adjacent marks avoid every old mark.
 word(d['word10'],n,F,10)
 print('Exact-ten 21/113 abstract target, with a forest-separator nonbiplanarity proof.')
 # A forest of removed vertices in a sphere triangulation cannot
 # separate two remaining vertices: join them along triangles,
 # crossing only edges having a nonremoved endpoint. Since an
 # embedded forest does not separate the sphere, this is possible.
 # A generic path through the traversed triangles gives the claimed
 # walk of nonremoved vertices, one chosen per crossed edge.
 assert F&K(T)=={(11,12),(13,14)}
 assert not any(e(u,v)in F for u,v in product(V,set(range(11))))
 # Thus each planar page is at least one edge below triangulation.
 assert len(F)>2*(3*n-7)==112
def growth(d,original):
 assert d['source']==original
 n=d['n'];E=set(map(tuple,d['edges']));Q=[set(map(tuple,p))for p in d['pages']]
 D=set(map(tuple,original['edges']));V=set(d['added_clique']);T=set(sum(original['guard_pairs'],[]))
 assert E==D|K(V)|{e(a,b)for a,b in product(T,V)}and V==set(range(15,n))
 assert E==set.union(*Q)and not Q[0]&Q[1]
 for q,r in zip(Q,d['rot']):planar_rotation(n,q,r)
 word(d['word'],n,E,9);assert set(d['marks'])==T|V and d['palette_at_least']==len(T|V)
 print('Native exact-nine chart',n,len(E),'distinct marked hues',len(T|V))
if __name__=='__main__':
 d=json.loads((P/'target.json').read_text());assert d['frame']==json.loads((P/'frame.json').read_text())
 target(d)
 A=json.loads(decompress(b85decode(''.join((P/'growth.b85').read_text().split()))))
 for x in A:growth(x,d['frame'])
