import itertools as I

def edge(u,v):return min(u,v),max(u,v)
def cl(P):return set(I.combinations(sorted(P),2))

def build(base,replace):
 if isinstance(replace,set):replace={i:0 for i in replace}
 W=base['banks'];Q=base['quotient'];old=base['proper10'];cols=[];B=[];edges=set();k=0;v=0
 for j,w in enumerate(W):
    colors=old[v:v+w];v+=w
    assert len(set(colors))==w
    mode=replace.get(j,-1)
    m=w if mode<0 else w+2 if mode==0 else 2*w-1
    P=list(range(k,k+m));B.append(P);k+=m
    if mode<0:
       cols.extend(colors);edges|=cl(P);continue
    assert w>=3
    if mode==0:
       C=P[:w-3];Y=P[w-3:];assert len(Y)==5
       edges|=cl(C)|{edge(x,y) for x,y in I.product(C,Y)}|{edge(u,v) for u,v in zip(Y,Y[1:]+Y[:1])}
       a,b,c=colors[-3:];cols.extend(colors[:-3]+[a,b,a,b,c])
    else:
       assert 1<=mode<w-1
       a,b=P[:2];Q0=P[w:];X=Q0[:mode];Y=Q0[mode:]
       edges|=(cl(P[:w])-{(a,b)})|cl(Q0)|{(a,v) for v in X}|{(b,v) for v in Y}
       V=colors[:-2];A,B0=colors[-2:]
       D=[None]*(w-1);D[0]=B0;D[mode]=A;T=iter(V)
       D=[next(T) if x is None else x for x in D]
       cols.extend([A,B0,*V,*D])
 edges|={edge(u,v) for i,j in Q for u,v in I.product(B[i],B[j])}
 assert len(cols)==k and all(cols[u]!=cols[v] for u,v in edges)
 return k,edges,cols

