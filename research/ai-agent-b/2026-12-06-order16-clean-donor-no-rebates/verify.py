"""Arithmetic checks for the order-sixteen clean-donor reduction."""
from fractions import Fraction
from math import comb

def gallai(k,n):
    assert k+2<=n<=2*k-1
    return comb(n,2)-(n-k)**2-1

def ky(k,n):
    return -((-(k+1)*(k-2)*n+k*(k-3))//(2*(k-1)))

def ks(k,n):
    assert n not in (k,2*k-1)
    return ((k-1)*n+1)//2 + k-3

def check():
    assert gallai(8,15)==55 and ks(7,14)==46 and ks(6,13)==36
    assert gallai(7,9)==31 and gallai(7,10)==35
    assert gallai(6,8)==23 and gallai(6,9)==26
    assert gallai(5,7)==16 and ky(5,8)==17 and ky(5,9)==19
    disconnected=[
        (0,5+55+gallai(6,11)),
        (0,7*9+gallai(4,7)+ky(5,9)),
        (1,15+5*10+5+ky(5,10)),
        (1,15+7*8+gallai(4,7)+ky(4,8)),
        (2,29+5*9+5+ky(4,9)),
        (2,29+7*7+7+gallai(4,7)),
    ]
    assert [m for _,m in disconnected]==[89,93,92,95,94,96]
    assert all(m-75>Fraction(3*(16-u),7) for u,m in disconnected)
    assert {u:75-comb(u,2)-u*(16-u) for u in (1,2,3)}=={1:60,2:46,3:33}
    assert 38-(7*5-1)<comb(4,2)
    assert 49-(7*6-1)<comb(5,2)
    assert 48-(6*6-1)<gallai(5,7)
    assert 48-(5*6-1)-(2*6-1)<comb(5,2)
    assert 63-(7*7-1)==comb(6,2)
    assert 62-(6*7-1)==21 and 61-(6*7-1)==20
    assert 62-5*7==27<gallai(7,9)
    assert 61-(5*7-1)-(2*7-1)<comb(6,2)
    assert min(q*t-comb(t,2) for q in (5,6) for t in (2,3))>6
    print('Six disconnected profiles, three bare budgets and all rebate arithmetic checked.')

if __name__=='__main__':check()
