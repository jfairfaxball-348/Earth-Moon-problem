"""Verify the two planar layers, exact-nine word, and noncentered packing property."""
from pathlib import Path
import itertools as I,json
from rotation_replay import verify_pages
def main():
    d=json.loads(Path(__file__).with_name('certificate.json').read_text())
    E=verify_pages(d);n=d['n'];assert n==35 and len(E)==185
    w=d['word9'];assert len(w)==n and len(set(w))==9 and all(w[u]!=w[v]for u,v in E)
    G=[0]*n;U=(1<<n)-1
    for u,v in E:G[u]|=1<<v;G[v]|=1<<u
    def ind(k):
        def search(A,S,j):
            if j==0:yield S;return
            while A.bit_count()>=j:
                a=A&-A;A^=a;u=a.bit_length()-1
                yield from search(A&~G[u],S|a,j-1)
        return search(U,0,k)
    assert next(ind(6),None)is None
    Q=list(ind(5));assert len(Q)==186
    assert all(a&b for a,b in I.combinations(Q,2))
    A=U
    for a in Q:A&=a
    assert not A
    assert len(d['pages'])==2
    # Eight classes cover at most one five-class and seven 4-classes (33).
    assert n>5+7*4
    print('35 vertices, 185 edges, two planar rotations, exactly nine colours')
    print('186 pairwise-intersecting independent five-sets, no common vertex, no independent six-set')
if __name__=='__main__':main()
