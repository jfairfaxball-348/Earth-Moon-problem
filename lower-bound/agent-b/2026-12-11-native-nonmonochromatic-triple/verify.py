"""Literal proof of a native three-site not-all-equal palette relation."""
import itertools as I,json
from pathlib import Path
from rotation_replay import verify_pages
def e(a,b):return tuple(sorted((a,b)))
def main():
    d=json.loads(Path(__file__).with_name('certificate.json').read_text());F=verify_pages(d);n=d['n']
    U=d['ports'];T=set(U);S=sorted(set(range(n))-T)
    assert n==20 and len(F)==101 and len(S)==17 and len(T)==3
    P=list(I.combinations(U,2))
    assert not any(e(a,b)in F for a,b in P)
    # The old 17-site interior forces nine colours, and each old site
    # sees some terminal. If all three terminals used one hue, that
    # hue would be unavailable everywhere in the interior.
    assert all(any(e(a,b)in F for a,b in I.combinations(W,2)) for W in I.combinations(S,3))
    assert all(any(e(u,t)in F for t in T)for u in S)
    for k,w in d['boundary_words'].items():
        assert len(w)==n and len(set(w))==9 and all(w[a]!=w[b]for a,b in F)
        q=sum((1<<i)for i,(a,b)in enumerate(P)if w[a]==w[b]);assert q==int(k)
    assert set(d['boundary_words'])=={'0','1','2','4'}
    print('20/101, two native rotations; precisely the four nonmonochromatic three-port partitions')
if __name__=='__main__':main()
