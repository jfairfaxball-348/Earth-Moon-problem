"""Check native rotations and the complete conditional copy implication."""
from itertools import product,combinations
from pathlib import Path
import json
from rotcheck import e,planar_rotation
def K(x):return set(combinations(sorted(x),2))
def word(w,n,E,k):
 assert len(w)==n and set(w)==set(range(k))
 assert all(w[u]!=w[v]for u,v in E)
def check(d,restored=False):
 n=d['n'];Q=[set(map(tuple,p))for p in d['pages']];E=set.union(*Q)
 assert n==14 and not Q[0]&Q[1]and E==set(map(tuple,d['edges']))
 for P,R in zip(Q,d['rot']):planar_rotation(n,P,R)
 return n,E
def reader(d):
 n,E=check(d);u,g=d['copy'];g0,h=d['guard'];a,b=d['inlet'];M=set(d['Moser']);C=set(d['clique'])
 assert g0==g and {a,b,g,h}|M|C==set(range(n)) and len(M)==7 and len(C)==3 and {u}<=M
 D=K({0,9,10,11})-{(9,11)}|K({1,7,8,11})-{(8,11)}|{(8,9)}
 assert M=={0,1,7,8,9,10,11}and E&K(M)==D
 # A diamond equates its two nonadjacent tips in any 3-colouring.
 # Both diamonds equate their tips with 11, contradicting 8--9.
 assert (8,9) in D
 # The induced rank-seven body is exactly the rank-four spindle
 # joined with a triangle.  Adding guard h gives rank eight.
 O=C|{g,h};H=M|C;old=K(O)|{e(x,y)for x,y in product(M,O)}|D
 assert E&K(set(range(12)))==old-{e(u,g)}
 assert e(a,b)not in E and all(sum(e(t,i)in E for i in (a,b))==1 for t in H)
 assert all(any(e(t,i)in E for i in (a,b))for t in (g,h))
 assert len(E) in (67,68,69)
 w=d['word_equal'];word(w,n,E,9);assert w[a]==w[b]and w[u]==w[g]
 if 'word8'in d:word(d['word8'],n,E,8)
 if 'word_inactive'in d:
  w=d['word_inactive'];word(w,n,E,9);assert w[a]!=w[b]and w[u]!=w[g]
 # In any equal-inlet word, the inlet hue and two distinct guard
 # hues exhaust three names. Only u can use g's hue; nobody in H
 # can use the other two. Since H requires seven, u must copy g,
 # and at most eight total colours cannot suffice with equal inlet.
 J={e(a if x==b else x,a if y==b else y)for x,y in E}
 assert len(J)==67>6*(n-1)-12
 print('Native nonclique named-guard reader',n,len(E),[u,g],'conditional rank nine; true inlet quotient exceeds planar capacity')
 return n,E
if __name__=='__main__':
 d=json.loads(Path(__file__).with_name('reader.json').read_text());n,E=reader(d);assert 'word8'in d
 print('Ordinary chromatic number eight verified; colour copy is conditional.')
