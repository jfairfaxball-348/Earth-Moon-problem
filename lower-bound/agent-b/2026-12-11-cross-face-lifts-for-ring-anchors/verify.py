"""Replay the finite integer width calculations in the accompanying proof."""
N=9
def row(d):
    s=[8-u for u in d]
    a=sum((-1)**i*w for i,w in enumerate(s))
    assert a%2==0
    x=a//2;W=[]
    for w in s:
        W.append(x);x=w-x
    assert x==W[0] and min(W)>0
    assert [W[i]+W[(i+1)%N] for i in range(N)]==s
    return W
def cross(W):
    return sum(W[i]*W[(i+1)%N] for i in range(N))
def main():
    expected=[129,136,130,134,132]
    for i,m in enumerate(expected):
        d=[0]*N;d[0]+=1;d[i]+=1
        W=row(d)
        assert sum(W)==35 and cross(W)==m
        print(i,W,m,4*sum(W)-8-m)
    W=row([0]*N)
    assert sum(W)==36 and cross(W)==144>4*sum(W)-8
    assert 2*37>8*N
    print('verified')
if __name__=='__main__':main()
