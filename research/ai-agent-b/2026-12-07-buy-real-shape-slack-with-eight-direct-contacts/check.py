"""Replay eight contact exchanges and the named induced density obstructions."""
import base64,gzip,json,runpy
from pathlib import Path
P=Path(__file__).resolve().parent
u=runpy.run_path(str(P.parent/'2026-12-07-spread-the-missing-right-hues-and-use-a-roomier-third-bank'/'check.py'))
es,e=u['es'],u['e']
a=json.loads(gzip.decompress(base64.b64decode((P/'direct-and-density.json.gz.b64').read_text())))
z,parent,templates=a['trade'];q=z['target'];E=u['lower_fork'](q,templates)
old=u['lower_fork'](parent,templates);A=old.copy();B=q['coverage_preserving_surgery']
assert len(B)==8 and len(old)==323 and len(E)==309
sets={p:set(r)for p,r in zip(q['probes'],q['reserves'],strict=True)}
for p,v,F in B:
    f=e(p,v);X=es(F)
    assert v in q['right'] and f not in A and X<=(A) and X=={e(k,v)for k in sets[p]}
    A=(A-X)|{f}
assert A==E
J,W,Q=u['u']['draw'](z,E);assert all(J.count(p)==1 for p in q['probes'])
print('eight real direct contacts save fourteen edges',q['n'],len(E),len(J),list(map(len,W)))
for src,S,m in a['obstruction']:
    D=es(src['edges']);K=set(S);assert len(K)==len(S)
    E={f for f in D if set(f)<=K};assert len(E)==m and m>6*len(K)-12
    u['u']['sheets'](len(src['map']),*map(es,src['pages']))
    E0=set.union(*map(es,src['pages']));J=src['map']
    assert D=={e(J[u],J[v])for u,v in E0} and len(E0)==len(D)
    u['u']['colour'](len(J),E0,src['nine'],9)
    print('specific projection exceeds the geometric cap',src['n'],len(D),len(K),m,6*len(K)-12)
