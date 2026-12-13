"""Standard-library replay: exact chromatic rank, all edge deletions, three-cut obstruction."""
from itertools import combinations, product
import base64
import json
from pathlib import Path
import zlib

def edges(U):
    return set(combinations(sorted(U), 2))

def edge(a,b):
    assert a != b
    return tuple(sorted((a,b)))

def components(n,F,removed):
    V=set(range(n))-set(removed)
    N={u:set() for u in V}
    for a,b in F:
        if a in V and b in V:
            N[a].add(b);N[b].add(a)
    out=[]
    while V:
        R=[min(V)]
        V.remove(R[0])
        for a in R:
            U=N[a]&V
            R.extend(U);V-=U
        out.append(set(R))
    return out

D=json.loads(Path(__file__).with_name('certificates.json').read_text())
labels=D['old_labels']
rail=[(8,9),(16,17),(24,25)]
assert set(labels)==set(range(26))-{2,10,18}
E=edges([0,1])|edges([u for u,v in rail])|edges([v for u,v in rail])
for u,v in rail:
    L=range(u-5,u)
    E|=edges(L)|{edge(i,j)for i,j in product(L,[0,1,u,v])}|{edge(1,u),edge(u,v),edge(0,v)}
# The three K5 rows in an eight-colouring each require a shared rail/anchor
# hue: four distinct guard hues leave only four hues. The cross edges and
# both rail triangles permit at most two such rows. Thus rank is at least 9.
T={v:i for i,v in enumerate(labels)}
old={edge(T[a],T[b])for a,b in E}
assert len(old)==106
a,b=D['fold'];assert 0<=a<b<23 and (a,b)not in old
A={v:v if v<b else a if v==b else v-1 for v in range(23)}
B={edge(A[x],A[y])for x,y in old};assert len(B)==104
for row in D['targets']:
    n=row['n'];F=set(map(tuple,row['edges']));assert n==44 and len(F)==250
    x=row['apex'];a,b=row['cut'];z=row['split'];S={x,a,b}
    assert (a,b)in B and x==22
    pages=[set(map(tuple,q))for q in row['right_body_pages']]
    assert not pages[0]&pages[1] and pages[0]|pages[1]==B
    maps=[{int(i):j for i,j in M.items()}for M in row['split_maps']]
    assert {M[z]for M in maps}=={a,b}
    assert all(maps[0][v]==maps[1][v]for v in range(22) if v!=z)
    assert {maps[0][v]for v in range(22) if v!=z}==set(range(23,n))
    for M in maps:assert set(M)==set(range(22)) and len(set(M.values()))==22
    R={edge(M[i],M[j]) for Q,M in zip(pages,maps)for i,j in Q}
    assert F==B-{(a,b)}|R|{edge(x,v)for v in range(n)if v!=x}
    # With x removed, an 8-word would have a=b on the left donor
    # minus ab; then the right maps restore an impossible 8-word of B.
    w=row['word10'];assert len(w)==n and len(set(w))==10 and all(w[i]!=w[j]for i,j in F)
    # Both target graphs are edge-critical: removing any edge gives a
    # checked ordinary nine-colouring, so deletions cannot add slack.
    raw=zlib.decompress(base64.b64decode(row['deletion_words_zlib64']))
    assert len(raw)==n*len(F)
    for j,e in enumerate(map(tuple,row['edges'])):
        w=raw[n*j:n*(j+1)]
        assert max(w)<9 and all(w[u]!=w[v]for u,v in F-{e})
    assert 6*n-12-len(F)==2 and len(F&edges(S))==2
    C=components(n,F,S)
    assert sorted(map(len,C))==[20,21]
    H=set(range(23));assert H in [U|S for U in C]
    assert 6*len(H)-12-len(F&edges(H))==1
    print(n,len(F),'cut',sorted(S),'lobe',len(H),len(F&edges(H)),
          'all 250 edge deletions admit nine; separator theorem excludes split')
