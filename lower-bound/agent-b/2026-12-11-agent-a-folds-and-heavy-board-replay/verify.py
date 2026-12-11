"""Replay native heavy boards and literal linking witnesses for the separate targets."""
import itertools as I,json
from pathlib import Path
from rotation_replay import verify_pages

def edge(a,b):return tuple(sorted((a,b)))
def stable(n,F,k):
    A=[((1<<n)-1)^(1<<u) for u in range(n)]
    for u,v in F:A[u]&=~(1<<v);A[v]&=~(1<<u)
    def go(M,S,j):
        if j==0:yield S;return
        while M.bit_count()>=j:
            t=M&-M;M^=t;u=t.bit_length()-1
            yield from go(M&A[u],S+(u,),j-1)
    return go((1<<n)-1,(),k)

def link(F,d):
    a=d['a'];Y=set(d['Y']);W={int(k):set(z)for k,z in d['merged_cliques'].items()}
    assert a not in Y and len(Y)==8 and all(e in F for e in I.combinations(sorted(Y),2))
    C={u for u in Y if edge(u,a)not in F}
    assert C and C==set(W)
    for u,Z in W.items():
        assert len(Z)==8 and a not in Z and not Y&Z and all(e in F for e in I.combinations(sorted(Z),2))
        assert all(edge(a,z)in F or edge(u,z)in F for z in Z)
def main():
    A=json.loads(Path(__file__).with_name('certificate.json').read_text())
    for d in A['native']:
        F=verify_pages(d);n=d['n'];w=d['word9']
        assert n==25 and next(stable(n,F,4),None)is None
        assert len(w)==n and len(set(w))==9 and all(w[u]!=w[v]for u,v in F)
        print(n,len(F),'native heavy board, exact nine')
    for k,i,n,m,d0 in A['links']:
        d=A[k][i];F=set(map(tuple,d['edges']));assert len(F)==m==len(d['edges'])
        w=d['word10'];assert len(w)==n and len(set(w))==10 and all(w[u]!=w[v]for u,v in F)
        if k=='cores':assert n==28 and next(stable(n,F,4),None)is None
        if k=='folds':
            S=d['source'];G=set(map(tuple,S['edges']));a=d['label_map']
            assert S['n']==28 and next(stable(28,G,4),None)is None
            assert F=={edge(a[u],a[v]) for u,v in G} and all(u!=v for u,v in F)
        if k=='light':
            L=set(d['light']);assert n==30 and len(L)==5
            assert next(stable(n,F,5),None)is None
            assert all(len(L&set(q))>=2 for q in stable(n,F,4))
            assert all(any(e in F for e in I.combinations(q,2))for q in I.combinations(sorted(L),3))
        link(F,d0)
        print(k,i,n,m,'exact ten, nonbiplanar by literal linking')
if __name__=='__main__':main()
