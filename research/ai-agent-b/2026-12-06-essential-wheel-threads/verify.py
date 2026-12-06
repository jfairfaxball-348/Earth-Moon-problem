"""Check the wheel core obstruction and literal exact-ten controls."""
import argparse,gzip,json
from pathlib import Path
from core import witnesses,literal
from palette_core import path_int

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('controls',type=Path);a=p.parse_args()
 with gzip.open(a.controls,'rt') as f:Q=json.load(f)
 for h in Q:
    b=h['hub'];W=h['rim'];V=h['spokes'];n,E,B,M=literal(b,W,V)
    assert n==h['n'] and E==set(map(tuple,h['edges']))
    C=h['proper10'];assert len(C)==n and all(type(c)==int and 0<=c<10 for c in C) and all(C[u]!=C[v] for u,v in E)
    H=tuple(path_int((b,*p,w),9) for p,w in zip(V,W))
    assert list(map(list,H))==h['terminal_intervals']
    assert witnesses(9,b,W,H) is None
    alive=[i for i,(w,R) in enumerate(zip(W,H)) if R!=(max(0,b+w-9),min(b,w))]
    assert len(alive)==3
    print(n,len(E),alive)
