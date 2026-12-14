"""Exact integer checks of the finite tables. Symbolic inequalities are proved in the note."""
from math import comb
if not __debug__:
    raise SystemExit('Enable assertions')

def up(a,b):
    return -(-a//b)

def base(k,n):
    assert n>=k and n!=k+1
    if n==k:
        return comb(k,2)
    if n<2*k-1:
        q=n-k
        return up((k-1)*n+q*(k-q)-2,2)
    return up((k-2)*(k+1)*n-k*(k-3),2*(k-1))

def f10(r,alpha3=False):
    if r==19:
        return 95
    if r==20:
        return 100
    if alpha3 and r in (21,22):
        return {21:103,22:107}[r]
    return base(10,r)

def triple(k,n,r,cost):
    b=n-r
    assert b>=3
    return cost+(k-1)*b-comb(b,2)+3

def small():
    for n,cap in [(21,102),(22,106)]:
        L=[triple(10,n,r,base(9,r)) for r in range(11,n-2)]
        assert [i for i,v in enumerate(L,11) if v<=cap]==list(range(11,n-9))
        print('9-critical subgraph in order',n,'for r starting at 11',L)
        for r in range(11,n-2):
            b=n-r
            cut=2*(cap-base(9,r))-9*b
            if r>=12:
                assert cut<r or L[r-11]>cap
            else:
                assert cut=={21:14,22:13}[n]
                assert cut-(r-2)<b
                for s in range(1,10):
                    t=11-s
                    assert max(s*(8-s+1),t*(8-t+1))+11-s>cut

def upper():
    print('11-critical order, cap and minimum from each possible 10-critical order')
    for n in range(13,20):
        assert base(11,n)>6*n-12
    for r in range(12,16):
        assert base(10,r)>6*r-12
    for n in range(20,26):
        cap=6*n-12
        assert n*(n-9)>2*cap
        L=[triple(11,n,r,f10(r)) for r in range(16,n-2)]
        print(n,cap,L)
        assert all(x>cap for x in L[:5])
        for r in range(21,n-2):
            assert base(10,r)+40>cap
        M=[triple(11,n,r,f10(r,True)) for r in range(16,n-2)]
        assert [i for i,x in enumerate(M,16) if x<=cap]==([22] if n==25 else [])
    for h in range(5):
        for m in range(9):
            if 6*h+m>26:
                continue
            l=25-h-m
            assert l>8 and l-8>12-m
            if l<=16:
                assert m+h<12
            if 3*(11-h)<=25-h:
                assert h==4 and h*(l-10)>26

def frontier():
    L=[triple(11,26,r,f10(r))+3 for r in range(16,23)]
    assert L==[144,146,146,150,151,145,144]
    A=[triple(10,22,r,base(9,r))+3 for r in range(11,19)]
    assert all(x>104 for x in A[1:])
    assert 104-50-9==45 and 104-50+45==99
    assert max(comb(q,2)+11-q+comb(11-q,2) for q in range(3,9))==39
    M=[triple(11,26,r,f10(r,True)) for r in range(16,23)]
    assert M==[141,143,143,147,148,146,144]
    assert [30+(144-x)-3*(26-r-3) for r,x in enumerate(M[:3],16)]==[12,13,16]
    print('Order 26 bounds with a four-set',L,'and with a triple after its exclusion',M)
    print('Order 22 bounds with a four-set',A)

def last_order():
    L=[triple(10,23,r,base(9,r)) for r in range(11,21)]
    assert L==[95,103,109,113,115,115,113,114,113,112]
    assert base(9,20)+28==113
    caps=[2*(112-base(9,r))-9*(23-r) for r in (11,12,13)]
    assert caps==[16,13,12]
    for a in (14,15):
        assert 3-(16-a)>a-3-11
    assert [h*(23-h)-9*h-17 for h in (2,3)]==[7,16]
    assert 9+17-2*5==16 and 8+3*2<16
    assert 144-113==31 and 3*(26-2-20+1)>10
    for h in range(5):
        for m in range(9):
            if 7*h+m>28:
                continue
            l=26-h-m
            assert l>8 and l-8>12-m and m+h<=10
            if 3*(11-h)<=26-h:
                assert h==4 and not m
                assert [(x,y,z) for x in (7,8) for y in (7,8) for z in (7,8)
                        if x<=y<=z and x+y+z==l]==[(7,7,8)]
    print('Order 23 edge bounds for r starting at 11',L)
    print('Order 23 cut caps',caps,'and final order 26 degree counts checked')

def exterior():
    for n in list(range(12,21)):
        assert f10(n)>6*n-21
    print('Order 12 to 20 lower bounds for 10-critical graphs without K9')
    print([f10(n) for n in range(12,21)])

def sanity():
    # Sample the formulas as a transcription check, not a proof for unbounded k.
    for k in range(10,151):
        for b in range(3,k-1):
            assert triple(k,2*k-1,2*k-1-b,base(k-1,2*k-1-b))==k*k-3+(b-3)*(k-2-b)
        for b in range(4,k-1):
            assert triple(k,2*k,2*k-b,base(k-1,2*k-b))==k*k+k-7+(b-4)*(k-2-b)
        assert base(k-1,2*k-3)==k*k-3*k+1
        for b in range(0,k-5):
            r=2*k-6-b
            assert triple(k-1,2*k-3,r,base(k-2,r))==k*k-3*k+2+k-4+b*(k-6-b)
        a=k*k-1-base(k-1,k+1)
        assert (k-1)**2-a==comb(k-1,2)-4
        assert 2*a-(k-1)**2==k+7
        assert a+comb(k-1,2)-3==(k-1)**2+1
        assert k*k-6*k+8-comb(k-2,2)-comb(k-4,2)==k-5
    print('Formula transcription checks passed')
if __name__=='__main__':
    sanity()
    small()
    upper()
    exterior()
    frontier()
    last_order()
