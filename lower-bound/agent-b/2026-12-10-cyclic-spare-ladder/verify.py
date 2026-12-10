from itertools import product,combinations
from pathlib import Path
import subprocess,sys,json
from rotation import rotation,e

HERE=Path(__file__).resolve().parent
PARENT=HERE.parent/'2026-12-10-two-name-spare-readout'
if not PARENT.exists():PARENT=HERE.parent/'native-two-name-readout-package'
subprocess.run([sys.executable,str(PARENT/'verify_well.py')],check=True)
SOURCE=json.loads((PARENT/'well-readout.json').read_text())
H=SOURCE['leaf'];D=json.loads((HERE/'certificate.json').read_text())
C=D['cells']
def edges(d):
    P=[set(map(tuple,p))for p in d['pages']]
    assert not P[0]&P[1]
    for p,r in zip(P,d['rot'],strict=True):
        assert len(r)==d['n']
        rotation(r,p)
    return P
P0=edges(H);L=[edges(q)for q in C]
S=[set(map(tuple,p))for p in SOURCE['readout']['source_pages']]
assert L[1]==[S[0],S[1]|{(6,13)}]
assert [sum(map(len,x))for x in L]==[53,57]
authority={0,1,2,3,4,5,7}
for h,c in enumerate(C):
    assert c['flags']==[[10,11],[8,9],[10,13]]
    assert not any(13 in f for f in L[h][1-h])
    assert {f for f in L[h][h]if 13 in f}=={(6,13)}
    if h==0:
        rotation(c['ghost'],L[h][0]|{(10,11),(10,13)})
    else:
        rotation(c['ghost_in'],L[h][0]|{(10,11)})
        rotation(c['ghost_out'],L[h][1]|{(10,13)})
    E=L[h][0]|L[h][1]
    assert set(combinations(sorted(authority),2))<=E
    assert (8,10) in E
    assert all(e(q,w)in E for q in authority for w in (6,12))
    for u,v,w in [(8,9,6),(10,11,12)]:
        assert all(e(u,q)in E or e(v,q)in E for q in authority|{w})
    # Both active pairs spend the two distinct colours outside the seven
    # authority names. The left well must copy the right selected end 10.
    assert set(c['word'])==set('0123456')
    for k,w in c['word'].items():
        k=int(k)
        assert len(w)==14 and all(w[a]!=w[b]for a,b in E)
        assert k==sum((w[a]==w[b])<<j for j,(a,b)in enumerate(c['flags']))
        if k&5==0:assert w[11]==w[13]
        if k&3==3:assert w[6]==w[10]
# Each cell forbids 111 and admits the other seven masks. When both seam
# comparisons are false we may insist on the same off-root hue.

def aug(Z,loop=False):
    P=[set(q)for q in P0];N=Z['n']
    pre=35;start_phase=0
    if loop:
        vals=Z['seams']
        assert vals[0]==35 and len(set(vals))==len(vals)==len(Z['stages'])
        assert Z['seam_phases'][0]==0
    used=set(range(36));maps=[]
    for i,S in enumerate(Z['stages']):
        M={int(u):v for u,v in S['map'].items()}
        assert set(M)==set(range(14)) and len(set(M.values()))==14 and M[10]==2
        kind,flip=S['kind'],S['flip']
        assert flip==start_phase and C[kind]['native_in']==0
        assert C[kind]['native_out']==kind
        end_phase=flip^kind
        if loop:
            j=(i+1)%len(vals)
            assert (M[11],M[13])==(vals[i],vals[j])
            assert Z['seam_phases'][i]==flip and Z['seam_phases'][j]==end_phase
        else:
            assert (S['input'],S['output'])==(M[11],M[13]) and M[11]==pre
            pre=M[13]
        trim={u for u in range(14) if u not in (10,11,13)}if loop else {u for u in range(14) if u not in (10,11)}
        assert not set(M[u]for u in trim)&used
        if loop:assert not set(M[u]for u in trim)&set(vals)
        used.update(M.values())
        for h in (0,1):
            E0={e(M[u],M[v])for u,v in L[kind][h^flip]}
            assert not (P[0]|P[1])&E0
            P[h]|=E0
        maps.append((kind,M));start_phase=end_phase
    assert set(range(N))==used and edges(Z)==P
    if loop:
        assert start_phase==0 and N in (71,83)
        assert sum(map(len,P))==(340 if N==71 else 401)
        for h,r in enumerate(Z['all_seam_ghosts']):
            rotation(r,P[h]|{e(2,v)for v,q in zip(vals,Z['seam_phases'],strict=True)if h==q})
    else:
        assert N==84 and sum(map(len,P))==401
        assert Z['terminal']==[2,pre]
        assert not any(pre in f for f in P[1-start_phase])
        rotation(Z['last_ghost'],P[start_phase]|{e(2,pre)})
    return P,maps

def verify_all(Z,loop=False):
    P,maps=aug(Z,loop)
    F=P[0]|P[1]; n=len(maps)
    count=0
    for state,base in H['words'].items():
        state=int(state);z0=(state>>3)&1
        for tail in product((0,1),repeat=n-1 if loop else n):
            z=(z0,)+tail+((z0,)if loop else ())
            for x in product((0,1),repeat=n):
                keys=[a+2*b+4*c for a,b,c in zip(z,x,z[1:])]
                if 7 in keys:continue
                word=list(base)+[-1]*(Z['n']-36)
                root=word[2];neutral=word[35]if not z0 else (root+1)%9
                for i,(k,(kind,M))in enumerate(zip(keys,maps,strict=True)):
                    local=C[kind]['word'][str(k)]
                    colors=(root, root if z[i] else neutral, root if z[i+1] else neutral)
                    f={}
                    for j,to in zip((10,11,13),colors,strict=True):
                        q=local[j]
                        assert q not in f or f[q]==to
                        f[q]=to
                    assert len(f.values())==len(set(f.values()))
                    f.update(zip(sorted(set(range(9))-f.keys()),sorted(set(range(9))-set(f.values())),strict=True))
                    for j,u in M.items():
                        if word[u]!=-1:assert word[u]==f[local[j]]
                        else:word[u]=f[local[j]]
                    assert (word[M[8]]==word[M[9]])==bool(x[i])
                assert set(word)==set(range(9))
                assert all(word[u]!=word[v]for u,v in F)
                count+=1
    print('closed loop'if loop else 'open ladder',Z['n'],sum(map(len,P)),count,'admissible modes, each has a proper nine-word')

verify_all(D['chain'])
for p in D['loops']:verify_all(p,True)
