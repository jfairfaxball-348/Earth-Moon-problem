import itertools
from collections import defaultdict
W=tuple(range(1,8))
M={w:tuple(x for x in range(512) if x.bit_count()==w) for w in W}
Y={(a,b):[sum(1<<j for j,v in enumerate(M[b]) if not u&v) for u in M[a]] for a,b in itertools.product(W,repeat=2) if a+b<=8}
def step(a,b,x):
    z=0
    while x:
        q=x&-x;x^=q;z|=Y[a,b][q.bit_length()-1]
    return z

def palette(c,a,b,X):
    t=[(c&v).bit_count() for i,v in enumerate(M[b]) if X>>i&1]
    assert set(t)==set(range(min(t),max(t)+1));return (min(t),max(t))

def paths(a,b):
    c=(1<<a)-1;B=defaultdict(list)
    def make(p,mp):
        if len(p)>1 and p[-1]==b:
            I=palette(c,a,b,mp)
            if I!=(max(0,a+b-9),min(a,b)):
                parts=p[1:-1];ok=True
                for i in range(len(parts)):
                    for j in range(i+1,len(parts)+1):
                        q=parts[i:j]
                        if sum(q)<3:continue
                        e=sum(u*v for u,v in zip(q,q[1:]))
                        if e>4*sum(q)-8 or e+sum(w*(w-1)//2 for w in q)>6*sum(q)-12:ok=False;break
                    if not ok:break
                if ok:
                    vals=[]
                    for f in (lambda x:4*x,lambda x:6*x-x*(x-1)//2):
                        for u,v in itertools.product((0,1),repeat=2):
                            vals.append(min(sum(w*f(q) for w,q in zip(l,parts))-sum(x*y*s*t for x,y,s,t in zip(p,p[1:],(u,*l),( *l,v)))
                                            for l in itertools.product((0,1),repeat=len(parts))))
                    B[I,int(len(p)==2)].append((p,vals))
        if len(p)<8:
            for q in W:
                if p[-1]+q<=8 and (len(p)<2 or sum(p[-2:])+q>=10):make((*p,q),step(p[-1],q,mp))
    make((a,),1<<M[a].index(c))
    return B

