"""Replay a forced match in exactly eight and two distinct exact-ten targets."""
from pathlib import Path
import itertools as I,json
from verify import K,proper,verify
DIR=Path(__file__).parent
D=json.loads((DIR/'hff-native.json').read_text())
D.update(profile='HFF',modes=11*6*6-1)
verify(D)
assert [set(map(tuple,h))for h in D['holes']]==[
 {(2,i)for i in range(3,8)}|{(3,4)},
 {(10,i)for i in range(11,16)},
 {(18,i)for i in range(19,24)}]
# In eight colours each of the last two rows uses >=5 anonymous
# palette colours, requiring at least one anchor on its rail. Therefore
# each consumes exactly one of the two exclusive rail/anchor slots.
# With both slots used, the first row uses two distinct anonymous rail
# hues, leaving only four for its palette. Its K5-minus-edge leaf graph
# absolutely requires the missing leaf pair (3,4) to agree.
assert D['word'][3]==D['word'][4]
def e(a,b):return tuple(sorted((a,b)))
def cross(A,B):return {e(a,b)for a in A for b in B}
P=[7,14,21];S=[8,15,22];U=[list(range(p-5,p))for p in P];X=[T[0]for T in U]
G={(0,1)}|K(P)|K(S)
for p,s,U0 in zip(P,S,U):
 G|=K(U0)|cross(U0,[0,1,p,s])|{(1,p),(p,s),(0,s)}
A=cross([23],range(23))
expect=[G|A,(G-K(P))|cross([0],P)|K(X)|(A-cross([23],X))]
for tag,F in zip(('full-apex','three-actual-omissions'),expect):
 Q=json.loads((DIR/f'five-leaf-{tag}.json').read_text())
 assert Q['num_vertices']==24 and len(F)==129 and F==set(map(tuple,Q['edges']))
 assert set(Q['coloring'])==set(range(10)) and proper(F,Q['coloring'])
 # Full apex: among the eight non-apex hues, the distinct anchors leave
 # six anonymous hues. Five leaves exhaust five. Each row needs either
 # p in a's hue or s in q's hue; actual triangles allow each at most once.
 #
 # Triangular omission: a's hue is now forbidden at every p. Every row
 # that does not place the apex hue at x_i still has five distinct old
 # leaf hues, and must use q's hue at s_i. There is just one such slot.
 # At least two omitted x_i must therefore use the apex hue, contrary
 # to their actual triangle.
 print(tag,24,len(F),'exactly ten; no full planar split claimed')
