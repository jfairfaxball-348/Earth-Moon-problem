"""Replay finite graph facts supporting the shared-edge seam lemma."""
import itertools
import json
from pathlib import Path

p = json.loads(Path(__file__).with_name('certificate.json').read_text())

def parse(pages):
    z = [set(map(tuple, page)) for page in pages]
    assert not z[0] & z[1]
    return set.union(*z)

def valid(word, n, k, edges):
    assert len(word) == n and all(0 <= c < k for c in word)
    assert all(word[a] != word[b] for a,b in edges)

d=p['src']
E=parse(d['pages'])
assert d['n']==27 and len(E)==129
r,b,c,A,B=d['rank9_decomp']
A,B=set(A),set(B)
assert len(A)==len(B)==14 and A&B=={r}=={2} and A|B==set(range(27))
L,R=({e for e in E if set(e)<=s} for s in [A,B])
assert len(L)==len(R)==64 and E-(L|R)=={(b,c)}=={(3,14)}
cones=[q|{(v,27) for v in s} for q,s in [(L,A),(R,B)]]
assert len(cones[0])==len(cones[1])==78 and cones[0]&cones[1]=={(2,27)}
valid(d['word9'],27,9,E)
assert len(p['delete_words'])==len(E)
for e,w in zip(sorted(E),p['delete_words']):
    valid(w,27,8,E-{e})
print('two saturated shared-edge patches; all 129 edge deletions admit eight')

K=parse(p['fold'])
H=list(map(tuple,p['ports']))
assert H==[(14,26),(17,27),(20,27)] and (17,20) in K and len(K)==129
assert len(p['modes'])==8
for bits,w in zip(itertools.product([0,1],repeat=3),p['modes']):
    if not any(bits[1:]):
        assert w is None
        continue
    valid(w,30,9,K)
    assert all(bool(bit)==(w[a]!=w[b]) for bit,(a,b) in zip(bits,H))
w=p['release']
valid(w,30,9,K-{(17,20)})
assert all(w[a]==w[b] for a,b in H)
print('six literal residual modes; one-edge release of all three equalities')
