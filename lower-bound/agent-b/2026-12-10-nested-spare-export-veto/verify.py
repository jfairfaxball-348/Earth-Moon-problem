from itertools import combinations,product
import json
from pathlib import Path
from rotation import rotation
def e(a,b):return tuple(sorted((a,b)))
def K(V):return set(combinations(sorted(V),2))
D=json.loads(Path(__file__).with_name('certificate.json').read_text())
n=D['n'];P=[set(map(tuple,p))for p in D['pages']];E=P[0]|P[1]
assert n==14 and not P[0]&P[1]
for p,r in zip(P,D['rot'],strict=True):rotation(r,p)
p=D['exporter'];s,b=D['port'];t,u=D['name'];v,w=D['relay'];x,y=D['veto'];C=set(range(8))
assert (p,s,b,t,u,v,w,x,y)==(8,0,9,7,2,10,11,12,13)
assert E==K(C)|{e(j,p)for j in C-{s}}|{e(j,v)for j in C-{s,t}}|{e(j,w)for j in C-{s,u}}|{e(j,x)for j in C-{t}}|{e(j,y)for j in C-{u}}|{e(p,b),e(p,v),e(p,w),e(b,v),e(b,w),e(v,x),e(w,y),e(x,y)}
assert len(E)==69
# The core uses all eight colours in any putative 8-colouring.
# Exporter p is then named s. Relays v,w must use their names,
# so x and y cannot be coloured. This does not need vertex b.
# In nine colours, b=s would give p the spare. Then v,w must
# use their own names, forcing x and y to the spare, impossible.
W=D['word'];assert len(W)==14 and set(W)==set(range(9)) and all(W[a]!=W[b]for a,b in E)
for k in (13,14):
    V=sorted(set(range(14))-({b}if k==13 else set()));M={u:i for i,u in enumerate(V)}
    PP=[{(u,v)for u,v in P0 if u in M and v in M}for P0 in P]
    for L,Q in zip(PP,D['rot'],strict=True):
        rotation([[M[v]for v in Q[u]if v in M]for u in V],{e(M[u],M[v])for u,v in L})
    assert len(PP[0]|PP[1]) in (66,69)
    # Enumerate all colour modes with the actual palette fixed by a
    # common renaming, independently of the exhibited seed word.
    U=[u for u in V if u not in C];ee=PP[0]|PP[1]
    allowed=[set(range(9))-{j for j in C if e(j,i)in ee}for i in U]
    modes=set();ct=0
    for w0 in product(*map(sorted,allowed)):
        ww=dict(zip(sorted(C),range(8)))|dict(zip(U,w0))
        if not all(ww[a]!=ww[b]for a,b in ee):continue
        ct+=1
        mode=(ww[p]==s,ww[v]==t,ww[w]==u,ww[x]==t,ww[y]==u)
        if k==14:
            assert ww[b]!=0
            mode+= (ww[b]==0,)
        modes.add(mode)
    assert (ct,len(modes)) == ((8,8) if k==13 else (52,8))
    print(k,len(ee),[len(q)for q in PP],ct,'normalized words',sorted(modes))
for J in D['split']:
    n=J['n'];L=list(map(lambda p0:set(map(tuple,p0)),J['pages']))
    R0={int(u):v for u,v in J['map'].items()}
    assert len(R0)==3 and set(R0)=={p,v,w}
    assert len(set(R0.values()))==n-13
    assert J['flags']==[[0,u]for u in sorted(set(R0.values()))]
    assert not L[0]&L[1]
    for E0,E1,Q in zip(P,L,J['rot'],strict=True):
        E2={e(R0[z[0]if z[1]==b else z[1]],z[0]if z[1]==b else z[1])if b in z else z for z in E0}
        assert E2==E1
        rotation(Q,E1)
    E0=L[0]|L[1];U=list(range(8,n))
    domains=[set(range(9))-{j for j in C if e(u,j)in E0}for u in U]
    masks=set();count=0
    for w0 in product(*map(sorted,domains)):
        ww=list(range(8))+list(w0)
        if not all(ww[u]!=ww[v]for u,v in E0):continue
        count+=1;masks.add(sum((ww[u]==ww[v])<<i for i,(u,v)in enumerate(J['flags'])))
    assert masks==set(range(2**len(J['flags'])-1))
    print(n,len(E0),'native named NAND',len(J['flags']),sorted(masks),count)
