from itertools import product
from pathlib import Path
import json,sys
from replay import faces

def ext(E,w):
    N=[set(range(9))-{w[u]for u in range(31)if(u,v)in E}for v in range(31,38)]
    C=[(u-31,v-31)for u,v in E if u>=31]
    return sum(all(x[u]!=x[v]for u,v in C)for x in product(*N))

def main(base,new):
    b=json.loads(base.read_text());d=json.loads(new.read_text())
    assert b['n']==d['n']==38
    B=set(map(tuple,b['edges']));E=set(map(tuple,d['edges']))
    assert len(B)==202 and len(E)==206 and E-B=={(11,31),(19,31),(26,31),(28,31)}and B<=E
    P=[set(map(tuple,p))for p in d['pages']]
    assert len(P)==2 and not P[0]&P[1] and P[0]|P[1]==E and all(0<=u<v<38 for u,v in E)
    for p,r in zip(P,d['rot']):faces(38,p,r)
    w=d['word9'];assert len(w)==38 and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in E)
    a,x=d['blocked_words'];assert all(len(z)==31 and all(z[u]!=z[v] for u,v in B if v<31)for z in (a,x))
    def trace(z):
        return [ext(B,z),ext(B|{(26,31)},z),ext(B|{(28,31)},z),ext(E,z)]
    assert trace(a)==[8,0,8,0] and trace(x)==[8,8,0,0]
    print('verified 38/206, planar pages',list(map(len,P)),'and distinct mode cuts',trace(a),trace(x))
if __name__=='__main__':main(*(Path(x)for x in sys.argv[1:3]))
