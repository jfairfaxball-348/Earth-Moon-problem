"""Construct and verify a balanced 69-vertex exact-ten palette-clause target."""
import json
from itertools import combinations,product
from pathlib import Path
from rotation_replay import verify_pages,edge
D=Path(__file__).with_name('graphs.json')
a,b,x=11,10,12
q=json.loads(D.read_text())[0]
P=verify_pages(q);H=P[0]|P[1]
def donor_words():
    for rim in product(range(6,9),repeat=5):
        if any(rim[i]==rim[(i+1)%5]for i in range(5)):continue
        for a0,x0 in product(range(9),repeat=2):
            w=list(range(5))+list(rim)+[5,a0,x0]
            if all(w[u]!=w[v]for u,v in H):yield w
words=list(donor_words());assert len(words)==84
targets=[{(u,v)for u,v in product(range(10),repeat=2)if w[u]==w[a]and w[v]==w[x]}for w in words]
inputs=sorted(set.union(*targets));assert len(inputs)==10
optimal=None
for s in range(1,len(inputs)+1):
    optimum=next((C for C in combinations(inputs,s)if all(S&set(C)for S in targets)),None)
    if optimum:
        optimal=optimum;break
assert len(optimal)==8
F=H.copy();modules=[];w=q['word9'][:]
for i,(u,v)in enumerate(optimal):
    assert a!=u and x!=v
    U=list(range(len(w),len(w)+7));modules.append({'pair':[u,v],'sites':U})
    F|=set(combinations(U,2))
    remaining=set(range(10))
    for j,r in enumerate(U):
        S=[b,a if j<3 else u,x if j in(0,1,3)else v]
        assert len(set(S))==3
        F|={edge(r,h)for h in S}
        free=remaining-{w[h]for h in S};assert free
        c=min(free);remaining.remove(c);w.append(c)
assert len(w)==69 and len(F)==401 and set(w)==set(range(10))
assert all(w[u]!=w[v]for u,v in F)
# Any proper 9-colouring restricts to a normalisable old word. For its
# chosen covered pair, a=u and x=v in colour, with b distinct from both.
# Every private vertex of that K7 is then adjacent to all three occupied
# hues. The K7 cannot be coloured from six remaining hues.
for S in targets:assert S&set(optimal)
# Every putative clique meeting a module meets no other module, and
# each of its new vertices sees only three old sites. If at most four
# are new, there are at most seven in total. If five or more are new,
# only b sees them all, so at most eight in total.
for d in modules:
    U=set(d['sites']);deg={u:sum(edge(u,v)in F for v in U)for u in range(13)}
    assert deg[b]==7 and max(deg[u]for u in range(13)if u!=b)<=4
    assert all(sum(edge(u,v)in F for v in range(13))==3 for u in U)
candidate=dict(n=69,edges=sorted(F),word10=w,modules=modules)
path=D.with_name('candidate-69-401.json')
if __name__=='__main__':
    import sys
    if '--emit'in sys.argv:path.write_text(json.dumps(candidate,separators=(',',':'))+'\n')
    elif path.exists():assert json.loads(path.read_text())==json.loads(json.dumps(candidate))
    print('69/401 exact ten; K9-free; geometry unverified',optimal)
