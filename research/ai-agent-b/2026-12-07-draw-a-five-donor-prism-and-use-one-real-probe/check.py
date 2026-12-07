"""Recheck the true five-donor circuit and the rank-nine-plus-one construction."""
import base64,gzip,itertools as it,json,runpy
from pathlib import Path
import networkx as nx
P=Path(__file__).resolve().parent
a=runpy.run_path(str(P.parent/'2026-12-07-use-a-real-shared-seam-to-grow-a-four-hole-nine-donor'/'palette.py'))
es,e,join,palette,colour=map(a.get,('es','edge','join_pentagon','palette','colour'))
def cross(z,C):
    q=z['target'];old=q['parent'];R=palette(old);E=es(q['edges']);J,W,Y=a['draw'](z,E)
    assert E==R|es(q['added_original']) and len(E)==len(R)+5
    colour(q['n'],E,q['colouring10'],10)
    assert len(C)==len(set(C))==9
    k=0;rim={e(C[i],C[(i+1)%len(C)])for i in range(len(C))};assert rim<=W[k]
    probes=old['probes'];S=set(old['right']+probes+sum(old['reserves'],[]))
    parts=[{u for u in C if J[u] in set(D)-S}for D in old['maps']]
    assert len(parts)==5 and all(parts) and sum(map(len,parts))==9 and all(J.count(J[u])==1 for u in C)
    pp=[J.index(p)for p in probes];assert all(J.count(p)==1 for p in probes)
    Q={e(pp[i],pp[(i+1)%5])for i in range(5)};assert Q<=W[k]
    assert all(any(e(p,u)in W[k]for u in A)for p,A in zip(pp,parts,strict=True))
    cross0=set()
    for i,j,h,x,y in z['private_portals']:
        assert h==k and x in parts[i] and y in parts[j] and j==(i+1)%5
        cross0.add(e(J[x],J[y]));assert e(x,y) in rim
    assert cross0==es(q['added_original'])
    labels=[next(i for i,W0 in enumerate(parts)if u in W0)for u in C]
    assert sum(labels[i]!=labels[(i+1)%len(C)]for i in range(len(C)))==5
    print('private 9-rim, true probe 5-rim, five spokes on one sheet',q['n'],len(E),len(J),list(map(len,W)))
def single(z,row,charts):
    q=z['target'];E=es(q['edges']);J,W,Y=a['draw'](z,E)
    right=q['right'];join(E,right,6)
    V=es(row['edges']);p=row['probe'];U=set();B=[]
    for h,m,g in zip(charts,row['maps'],row['deleted_edges_local'],strict=True):
        D=es(f for P0 in h['pages']for f in P0);join(D,range(1,12),6)
        G=nx.Graph(f for f in D if min(f)>0);assert all(G.degree[x]==10 for x in g)
        assert e(*g)in D and m[0]==p
        U|={e(m[u],m[w])for u,w in D-{e(*g)}};B.append((m[g[0]],m[g[1]],set(m)))
    assert B[0][0]==B[1][0] and B[0][2]&B[1][2]=={p,B[0][0]}
    assert e(B[0][1],B[1][1])==tuple(row['bridge'])
    assert V==U|{tuple(row['bridge'])}
    # An eight-word of a deleted Q makes its removed edge's endpoints equal.
    # Their shared vertex therefore forces equal endpoints of the new bridge.
    L=q['donor_map'];assert es(q['donor_edges'])==V and L[p]==q['probe'] and len(set(L))==len(L)
    assert {e(L[u],L[v])for u,v in V}<=E
    S=set(row['omit']);assert set(q['reserves'])=={L[u]for u in S}
    assert all(e(q['probe'],L[u])in E for u in set(range(p))-S)
    assert all(e(q['probe'],v)in E or all(e(r,v)in E for r in q['reserves'])for v in right)
    assert J.count(q['probe'])==1
    colour(q['n'],E,q['colouring10'],10)
    print('one actual probe against a native nine-colour right bank',q['n'],len(E),len(J),list(map(len,W)))
if __name__=='__main__':
    D=json.loads(gzip.decompress(base64.b64decode((P/'circuits-and-one-probe.json.gz.b64').read_text())))
    for x,C in D['cross']:cross(x,C)
    for x,row,charts in D['single']:single(x,row,charts)
