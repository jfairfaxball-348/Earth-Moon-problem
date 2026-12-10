"""Pure replay of five native actual four-seat C4s and their chromatic rank."""
import itertools as I,json
from pathlib import Path
from rotation_replay import verify_pages,edge

def face_key(L):
    t=min(range(len(L)),key=lambda j:L[j])
    return tuple(L[t:]+L[:t])
def faces(R):
    live={(u,v)for u,L in enumerate(R)for v in L};F=set()
    while live:
        a,b=st=min(live);out=[]
        while (a,b)in live:
            live.remove((a,b));out.append(a);a,b=b,R[b][(R[b].index(a)-1)%len(R[b])]
        assert (a,b)==st
        F.add(face_key(out))
    return F
def ind(A,S,k):
    if not k:
        yield 0;return
    while S.bit_count()>=k:
        b=S&-S;S^=b;u=b.bit_length()-1
        for z in ind(A,S&~A[u],k-1):yield z|b
def word(w,n,E):return len(w)==n and all(0<=c<9 for c in w) and all(w[u]!=w[v]for u,v in E)
def check(d,P):
    n=d['n'];assert n==38;E=verify_pages(d)
    assert word(d['escape9'],n,E)
    r=tuple(d['reserve']);assert r==(34,35)and r in set(map(tuple,d['pages'][0]))
    w=d['rank9_before'];assert word(w,n,E-{r}) and w[34]==w[35]
    N=[0]*n
    for u,v in E:N[u]|=1<<v;N[v]|=1<<u
    assert min(z.bit_count()for z in N)>=9
    assert next(ind(N,(1<<n)-1,6),None)is None
    count=sum(1 for z in ind(N,(1<<n)-1,5));assert count==d['I5']>0
    M=d['mark17'];assert len(set(M))==17 and next(ind(N,sum(1<<u for u in M),3),None)is None
    # Seven or eight colours could cover at most sixteen of these marks.
    assert min(M)>=0 and max(M)<n
    role=[[(34,35),(36,37)],[(34,36),(35,37)]]
    assert {p for p in E if p[0]>=34}==set(role[0]+role[1])
    for j,Q in enumerate(d['pages']):
        S=set(map(tuple,Q));B=set(map(tuple,P['pages'][j]))
        A=d['polygons'][j];assert len(A)==2
        D=[set(map(tuple,c))for _,c in A];assert not D[0]&D[1] and D[0]|D[1]<=B
        T=B-D[0]-D[1];assert T<=S
        R=[[v for v in L if edge(u,v)in T]for u,L in enumerate(P['rot'][j])]
        F=faces(R)
        for (L,c),H in zip(A,role[j]):
            assert len(L)==len(set(L)) and len(L)>=3
            assert face_key(L)in F or face_key(L[::-1])in F
            for v in H:assert {u for u,w in S if w==v and u<34}<=set(L)
        assert set(role[j])<=S
        for u,v in S-T:
            if v>=34:continue
            assert any({u,v}<=set(L)for L,_ in A)
    print('verified native four-seat cycle',n,len(E),'fives',count,'rank nine')
if __name__=='__main__':
    p=json.loads(Path(__file__).with_name('certificate.json').read_text())
    for q in p['sources']:
        U=verify_pages(q);assert q['n']==34 and len(U)==191 and word(q['word9'],34,U)
    for d in p['growth']:check(d,p['sources'][int(d['case'])%2])
