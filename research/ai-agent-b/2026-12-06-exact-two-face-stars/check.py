"""Replay the exact full-face / adjacent boundary-sector atlas without SAT."""
import argparse,collections,gzip,itertools,json
from pathlib import Path

def read(p):return json.loads(p.read_text())
def gzip_read(p):return json.loads(gzip.decompress(p.read_bytes()))
def pack(vals):
    out=0
    for u in vals:out|=1<<u
    return out
def ints(m,n):return [v for v in range(n) if m>>v&1]

def check_rotation(n,G,faces):
    # Faces are a rotation certificate. The next directed half-edge
    # gives the cyclic neighbour successor, regardless of library version.
    around=[{} for _ in range(n)]
    directed=set()
    for face in faces:
        k=len(face);assert k>=3
        for i in range(k):
            a,b,c=(face[(i+j)%k] for j in range(3))
            assert 0<=a<n and 0<=b<n and 0<=c<n
            assert (a,b) not in directed and a not in around[b]
            directed.add((a,b));around[b][a]=c
    assert directed=={v for a,b in G for v in ((a,b),(b,a))}
    assert n-len(G)+len(faces)==2
    N=[set() for _ in range(n)]
    for a,b in G:
        N[a].add(b);N[b].add(a)
    connected={0};queue=[0]
    for a in queue:
        for b in N[a]-connected:connected.add(b);queue.append(b)
    assert len(connected)==n
    for I in around:
        assert set(I)==set(I.values()) and I
        v=min(I);seen={v}
        while I[v] not in seen:
            v=I[v];seen.add(v)
        assert I[v]==min(I) and len(seen)==len(I)

def sector_records(fs):
    # Independently walk both oriented directions between the two anchors.
    out=[]
    for F in fs:
        for i in range(len(F)):
            for q in range(1,len(F)):
                a,b=set(),set()
                for k in range(q+1):a.add(F[(i+k)%len(F)])
                for k in range(q,len(F)+1):b.add(F[(i+k)%len(F)])
                out.append((pack(a),pack(b)))
    return out

def check(archive):
    r=archive['root'];n=r['n'];R=archive['rotations'];z=archive['receipt']
    assert n==38 and len(R)==163 and z['state']=='complete'
    P=[set(map(tuple,r[f'edges_part{i}'])) for i in (1,2)]
    G=set.union(*P);assert len(G)==193 and not P[0]&P[1]
    base=z['colours_root'];assert len(base)==n and set(base)<=set(range(9))
    assert all(base[u]!=base[v] for u,v in G)
    one={tuple(map(int,key.split(','))):c for key,c in z['single'].items()}
    two={tuple(map(int,key.split(','))):c for key,c in z['pair'].items()}
    for profiles,c in itertools.chain(one.items(),two.items()):
        assert all(0<m<1<<n for m in profiles)
        assert len(c)==n+len(profiles) and set(c)<=set(range(9))
        assert all(c[u]!=c[v] for u,v in G)
        for j,m in enumerate(profiles):
            assert all(c[u]!=c[n+j] for u in ints(m,n))
        if len(profiles)==2:assert c[n]!=c[n+1]
    U1=set();U2=set();seen=set();total=collections.Counter()
    for ix,(r,a) in enumerate(zip(R,z['roots'],strict=True)):
        assert ix==r['id']==a['id'] and not a['unknown']
        M=r['moves'];moved=tuple(sorted((j,*e) for j,e in M))
        assert len(moved)==(0 if ix==0 else 2) and moved not in seen
        seen.add(moved)
        A=[X.copy() for X in P]
        for j,e0 in M:
            assert j in (0,1)
            e=tuple(e0);A[j].remove(e);A[1-j].add(e)
        assert set.union(*A)==G and not A[0]&A[1]
        for Q,F in zip(A,r['faces']):check_rotation(n,Q,F)
        L=[[F for F in H if len(F)==len(set(F)) and len(F)>=3] for H in r['faces']]
        B=[[pack(F) for F in H] for H in L]
        C=[sector_records(X) for X in L]
        counts=collections.Counter()
        counts['single-total']=len(B[0])*len(B[1])
        for u,v in itertools.product(*B):
            if (u|v).bit_count()>=9:
                counts['single-high']+=1;U1.add((u|v,))
        for j in (0,1):
            others=B[1-j];k=len(others)
            counts['skew-total']+=len(C[j])*k*(k-1)
            # Project onto the eligible face index sets before pairing them.
            for f,g in C[j]:
                A0={i for i,m in enumerate(others) if (f|m).bit_count()>=8}
                A1={i for i,m in enumerate(others) if (g|m).bit_count()>=8}
                counts['skew-high']+=len(A0)*len(A1)-len(A0&A1)
                for i,h in itertools.product(A0,A1):
                    if i!=h:U2.add((f|others[i],g|others[h]))
        counts['dual-total']=len(C[0])*len(C[1])
        # This replay independently filters by the exact degree constraints:
        # orient the two layers and project candidates for each first sector.
        for g,h in C[0]:
            for u,v in C[1]:
                if (g|u).bit_count()>=8 and (h|v).bit_count()>=8:
                    counts['dual-high']+=1;U2.add((g|u,h|v))
        assert +counts==+collections.Counter(a['counts']), (ix,counts,a['counts'])
        total.update(counts)
    assert U1==set(one) and U2==set(two)
    print(dict(total))
    print('verified rotations',len(R),'literal high-degree one-stars',len(U1),'two-stars',len(U2))

def main():
    a=argparse.ArgumentParser();a.add_argument('archive',type=Path);p=a.parse_args()
    check(gzip_read(p.archive))

if __name__=='__main__':main()
