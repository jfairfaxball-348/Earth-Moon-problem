"""Replay real tied quiet veto, strict old-word cut, and two native extensions."""
from itertools import product
from pathlib import Path
import contextlib,io,runpy
import networkx as nx
ROOT=Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    env=runpy.run_path(str(ROOT/'replay-positive-transfer.py'))
globals().update({a:env[a]for a in ('load','verify','colour','edge','mapped','pairs','T','Pt','F')})
H=load(ROOT/'two-demand-positive-transfer.json')
Eh,Ph=verify(H,(21,99),[50,49]);Fh=pairs(H['missing'])
Q=load(ROOT/'B2340-quiet-wing-equality-2.json')
Eq,Pq=verify(Q,(13,60),[31,29])
r,s=Q['forced_if_equal'];g=Q['guard_pair']
assert (r,s,g)==(0,3,[11,12])
body={e for e in Eq if max(e)<11}
# K6 join C5: both endpoints of the one missing old edge are in the K6.
full=body|{(r,s)}
G=nx.Graph(sorted(full));L={u for u in G if G.degree(u)==10};C=set(G)-L
assert len(L)==6 and {r,s}<=L
assert len(C)==5 and nx.is_connected(G.subgraph(C)) and all(G.subgraph(C).degree(u)==2 for u in C)
assert all({edge(u,v)for v in set(G)-{u}}<=full for u in L)
assert all(any((u,v)in Eq for v in g)for u in range(11))
# Equal guard hue is excluded from the old K6+C5-e. If the cut endpoints
# differ, restoring that edge would properly colour K6+C5 with eight hues.
A=load(ROOT/'hub-quiet-veto.json')
Ea,Pa=verify(A,(31,159),[81,78]);m=dict(A['detector_map'])
assert set(m)==set(range(13)) and len(set(m.values()))==13
assert (m[r],m[g[0]],m[g[1]])==(1,18,17)
assert set(m.values()) & set(range(21))=={1,17,18}
new=tuple(A['new_edge'])
assert new==edge(m[s],15) and all(s not in p for p in Pq[1])
assert Pa[0]==Ph[0]|mapped(Pq[0],m)
assert Pa[1]==Ph[1]|mapped(Pq[1],m)|{new}
assert all(m[s] not in p for p in Pa[1]-{new})
assert (1,15) in Fh and all(not nx.check_planarity(nx.Graph(sorted(p|{(1,15)})))[0]for p in Ph)
w=A['word_before'];colour(w,31,Ea-{new})
assert w[17]==w[18] and w[1]==w[15]==w[m[s]]
Z=load(ROOT/'hub-two-hue-pressure.json')
Ez,Pz=verify(Z,(31,161),[82,79])
assert Pz[0]==Pa[0]|{(17,20)} and Pz[1]==Pa[1]|{(18,19)}
minima=load(ROOT/'two-demand-minima.json')
expected={z for z in minima if z[0]!=z[3] and z[1]!=z[2]}
assert set(Z['minima'])==expected
for z,p in Z['minima'].items():
    w=p['word'];colour(w,31,Ez)
    assert ''.join(map(str,w[17:21]))==z
    assert p['count']==minima[z]['count']==sum(w[u]==w[v]for u,v in Fh)
assert min(Z['minima'][z]['count']for z in expected if len(set(z))<=2)==2
B=load(ROOT/'one-sided-reciprocal-veto.json')
Eb,Pb=verify(B,(46,248),[125,123]);m=dict(B['transfer_map'])
assert set(m)==set(range(19)) and len(set(m.values()))==19
assert [m[u]for u in (17,18,12,1)]==[1,15,19,20]
for j,seam in enumerate(((1,19),(15,20))):
    p=mapped(Pt[j],m)
    assert p & Pa[j]=={seam} and Pb[j]==p|Pa[j]
w=B['samples']['dormant-all-gaps-distinct'];colour(w,46,Eb)
assert len(set(w[17:21]))==4
assert all(w[u]!=w[v]for u,v in Fh|mapped(F,m))
print('31/159 tied veto, 31/161 exact hue-pressure control, 46/248 one-sided arm')

D=load(ROOT/'two-tied-hub-vetoes.json')
Ed,Pd=verify(D,(41,217),[110,107])
m0,m1=list(map(dict,D['maps']))
assert D['roots']==[1,12] and D['targets']==[15,1]
assert [(m[r],m[g[0]],m[g[1]])for m in (m0,m1)]==[(1,18,17),(12,20,19)]
for m,B in [(m0,{1,17,18}),(m1,{12,19,20})]:
    assert set(m)==set(range(13)) and len(set(m.values()))==13
    assert set(m.values())&set(range(21))==B
assert not set(m0.values())&set(m1.values())
cut=pairs(D['cuts'])
assert cut=={(0,5),(5,8)}
tail={edge(m0[s],15),edge(m1[s],1)}
assert pairs(D['new_edges'])==tail
for j in (0,1):
    hull=Ph[j]-cut
    d0=mapped(Pq[j],m0);d1=mapped(Pq[j],m1)
    # A literal duplicate, if assigned to different pages by the sources,
    # may keep either owner, but no singly-owned source edge may be lost.
    candidate=hull|d0|d1|(tail if j else set())
    assert Pd[j]<=candidate
    assert candidate-Pd[j]<=Pd[1-j]
assert Ed==(Eh-cut)|mapped(Eq,m0)|mapped(Eq,m1)|tail
Fnew=Fh|cut
H0=ROOT/'replay-two-demand.py'
with contextlib.redirect_stdout(io.StringIO()):
    extends=runpy.run_path(str(H0))['extends']
from itertools import combinations
count=0
assert set(D['minima'])==set(minima)
for z,p in D['minima'].items():
    w=p['word'];k=p['count']
    colour(w,41,Ed)
    assert ''.join(map(str,w[17:21]))==z
    assert k==minima[z]['count']==sum(w[u]==w[v]for u,v in Fnew)
    E0=Eh-cut
    if z[0]==z[1]:E0=E0|{(1,15)}
    if z[2]==z[3]:E0=E0|{(1,12)}
    assert all(w[u]!=w[v]for u,v in E0)
    if k:
        for allowed in combinations(sorted(Fnew),k-1):
            assert not extends(E0|(Fnew-set(allowed)),list(range(17,21)),z)
            count+=1
assert count==198
print('41/217 both tied vetoes: exact cut minima, 198 tiny independent lower-bound tests')
