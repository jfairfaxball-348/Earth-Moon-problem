"""Check the original-label cap copies and disconnected right-half counts."""
import json,gzip,base64
import itertools as it
from pathlib import Path


def e(u,v):
    return tuple(sorted((u,v)))


def es(U):
    return {e(*f) for f in U}


def K(U):
    return es(it.combinations(U,2))


def main():
    path=Path(__file__).with_name('receipt.json.gz.b64')
    z=json.loads(gzip.decompress(base64.b64decode(path.read_text())))
    for a in z:
        E=es(a['edges'])
        C,D=a['body']
        p=a['p']
        u,v=C[:2]
        assert {u,v}==set(D[:2]) and p not in set(C+D)
        Q=set(C[:9]+D[:9]+[p])
        R=set(C[9:]+D[9:]+[p,u,v])
        assert Q&R=={p,u,v}
        assert E==(E&K(Q))|(E&K(R))
        for old in (C[:9],D[:9]):
            assert len(set(old))==9 and set(old)&R=={u,v}
            assert E&K(old)==K(old)-{e(u,v)}
        assert E&K(Q&R)=={e(u,p),e(v,p)}
        n,m=len(R),len(E&K(R))
        cap=2*(3*(n-1)-6)
        assert (a['n'],len(E),n,m,cap) in {(26,142,17,84,84),(27,145,13,62,60)}
        assert all(a['ten'][u]!=a['ten'][v] for u,v in E)
        print(f'{a["n"]}/{len(E)} right half {n}/{m}, cap {cap};', 'nonbiplanar' if m>cap else 'both right layers are forced triangulations after dropping opposite tips')


if __name__=='__main__':
    main()
