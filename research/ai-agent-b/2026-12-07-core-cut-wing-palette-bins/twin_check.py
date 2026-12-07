"""Verify that both true-nine donors literally share the old core-cut wing."""
import json
from pathlib import Path
from audit_asymmetric_apex import e,H11,color,planarity
from donor_check import donor
P=Path(__file__).resolve().parent
z=json.loads((P/'literal-two-wing-29-147.json').read_text())
a=z['core'];U,Q,W,V=donor(a);h=a['apex'];x,y=a['ends']
X=[set(map(tuple,R))for R in z['extra']];E=set.union(*X)
A=H11({e(x if u==y else u,x if v==y else v)for u,v in E},h)
assert A&W=={h,x}
P0=[Q[j]|(X[j^z['extra_flip']]-U)for j in (0,1)]
assert P0==[set(map(tuple,W))for W in z['pages']]
assert z['n']==29 and len(set.union(*P0))==147
planarity(P0,29);color(z['nine'],9,29,set.union(*P0))
print('Actual 29/147 twin wings:',list(map(len,P0)))
