"""Verify the literal mixed-donor rings and their probe spokes on the same sheet."""
import base64,gzip,json,runpy
from pathlib import Path
P=Path(__file__).resolve().parent
M=runpy.run_path(str(P.parent/'2026-12-07-spread-the-missing-right-hues-and-use-a-roomier-third-bank'/'check.py'))
u=M['u'];e,es=M['e'],M['es']
A=json.loads(gzip.decompress(base64.b64decode((P/'private-rings.json.gz.b64').read_text())))
for z,templates in A:
    q=z['target'];p=q['parent'];old=M['lower_fork'](p,templates);E=es(q['edges']);J,W,Y=u['draw'](z,E)
    assert E==old|es(q['added_original']) and len(E)==len(old)+3
    u['colour'](q['n'],E,q['colouring10'],10)
    C=z['whole_private_cycle'];assert len(C)==len(set(C))
    parts=[];X=set(p['right']+p['probes']+sum(p['reserves'],[]))
    for V in p['maps']:parts.append({v for v in C if J[v] in set(V)-X and J.count(J[v])==1})
    assert len(parts)==3 and all(parts) and sum(map(len,parts))==len(C)
    k=z['private_portals'][0][2]
    K={e(C[i],C[(i+1)%len(C)])for i in range(len(C))};assert K<=W[k]
    p0=[J.index(v)for v in p['probes']];assert all(J.count(v)==1 for v in p['probes'])
    assert u['cli'](p0)<=W[k]
    assert all(any(e(v,u)in W[k]for u in R)for v,R in zip(p0,parts,strict=True))
    assert es(q['added_original'])=={e(J[a],J[b])for i,j,h,a,b in z['private_portals'] if h==k and a in parts[i]and b in parts[j]and e(a,b)in K}
    print('actual wholly private ring and probe triangle',q['n'],len(E),len(J),list(map(len,W)),len(C),k)
