"""Independent verification of the native, joint-Hall-preserving reserve transfers."""
import json,itertools as I
from pathlib import Path
from rotation_replay import verify_pages,edge

def word(d,E,k):
    w=d[k]
    assert len(w)==d['n'] and set(w)==set(range(9))
    assert all(w[u]!=w[v]for u,v in E)
    return w

def related_lists(d,E,y,B):
    M={v:c for c,S in enumerate(d['marked_hue_classes'])for v in S}
    U=set(sum(B,[]));x=d['free_tail']
    assert set(M)==set(range(d['n']))-U-{x,y}
    assert all(M[u]!=M[v]for u,v in E if u in M and v in M)
    T=list(map(set,d['bank_hues']))
    assert len(T)==2 and len(T[0])==len(T[1])==2 and not T[0]&T[1]
    for P,K in zip(T,B):
        assert all(edge(u,v)in E for u,v in I.combinations(K,2))
        for u in K:
            assert edge(y,u)in E
            assert P<={M[v]for v in M if edge(u,v)in E}
    # Each K7 uses precisely all seven hues outside its two excluded ones;
    # the full tail y consequently has to lie in both disjoint excluded pairs.

def main():
    data=json.loads(Path(__file__).with_name('certificate.json').read_text())
    for j,K in enumerate(data['boards']):
        S=K['source'];d=K['physical'];n=d['n']
        E0={tuple(f)for p in S['pages']for f in p}
        E=verify_pages(d);r=tuple(d['reserve']);x=d['free_tail'];y=d['strong_tail']
        assert tuple(sorted((x,y)))==r and r in E and r not in E0
        Z={tuple(f)for f in d['spokes_dropped']}
        assert all(x in f for f in Z) and E==E0-Z|{r}
        assert [f for f in d['pages'][d['reserve_page']]if x in f]==[list(r)]
        W=word(d,E,'word9');B=word(d,E-{r},'rank9_before')
        assert B[x]==B[y] and [B[v]for v in range(n)if v!=x]==[S['word9'][v]for v in range(n)if v!=x]
        assert all(edge(y,next(v for v in f if v!=x))in E for f in E-{r}if x in f)
        related_lists(d,E,y,d['guards'])
        for R in K['regrown']:
            F=verify_pages(R)
            assert E<=F and F-E==set(map(tuple,R['added_guards']))
            assert all(x in f and edge(y,next(v for v in f if v!=x))in F for f in F-E)
            assert word(R,F-{r},'rank9_before')==B
            word(R,F,'word9')
            masks=[]
            for k in ('equal_omission_word','different_omission_word'):
                C=word(R,F,k)
                missing=[set(range(9))-{C[v]for v in Q}-{C[y]}for Q in d['guards']]
                assert all(len(A)==1 for A in missing)
                masks.append(missing[0]==missing[1])
            assert masks==[True,False]
        print(j,n,len(E),'reserve',r,'removed spokes',len(Z),'joint marked veto retained','regrown',len(K['regrown']))
if __name__=='__main__':
    main()
