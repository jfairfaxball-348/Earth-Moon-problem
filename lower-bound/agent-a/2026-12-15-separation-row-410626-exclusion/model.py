import importlib.util,json,sys
from itertools import combinations
from pathlib import Path
from shortfaces import build,edge
root=Path(__file__).resolve().parent
def read(f):return json.loads(Path(f).read_text())
spec=importlib.util.spec_from_file_location('proof',root/'triang-proofs.py')
P=importlib.util.module_from_spec(spec);spec.loader.exec_module(P)

def cnf(d,record,core):
    E=set(map(tuple,d['edges']));n=d['n']
    ownership=P.replay(d,record)
    B=build(n,E,ownership[1],60)
    J=B['J'];I=B['I'];F=B['faces']
    C=[list(c)for c in B['clauses']]
    C.extend([-J[e]]for e in sorted(ownership[0]))
    top=len(J)+len(I)
    def new():
        nonlocal top;top+=1;return top
    def bound(L,k):
        if len(L)<=k:return
        if k==0:C.extend([-v]for v in L);return
        old=[]
        for i,v in enumerate(L):
            if len(old)==k:C.append([-v,-old[-1]])
            if i+1==len(L):break
            S=[new()for _ in range(min(k,i+1))]
            C.append([-v,S[0]])
            C.extend([-x,y]for x,y in zip(old,S))
            C.extend([-v,-x,y]for x,y in zip(old,S[1:]))
            old=S
    for A,k in B['cards']:
        if k==1 and len(A)<40:C.extend([-x,-y]for x,y in combinations(A,2))
        else:bound(A,k)
    def oriented(t):
        a,b,c=sorted(t);return [I[a,b,c],I[a,c,b]]
    for typ,q,target,why in record['steps']:
        if typ!='face-pair':continue
        t=tuple(q);L=[]
        for pair,w in zip(P.face_pairs(E,t),why,strict=True):
            if w!=-2:continue
            third={v for a in pair for v in a}-set(t);assert len(third)==2
            z=new();L.append(z)
            C.extend([-z,*oriented((*t,v))]for v in sorted(third))
        assert L;C.append(L)
    J0=sorted(J)
    for q in core['cuts']:
        assert len(q)==len(set(q)) and all(0<=i<len(J)for i in q)
        assert P.sub({J0[i] for i in q})
        C.extend([[i+1 for i in q],[-i-1 for i in q]])
    for typ,v,e0,Z in core['links']:
        assert typ=='link' and v in e0 and tuple(e0)in J and len(Z)==len(set(Z))
        L={}
        for z in Z:
            assert len(J)<=z<len(J)+len(F)
            t=F[z-len(J)];assert len(t)==3 and v in t;j=t.index(v)
            a,b=t[(j-1)%3],t[(j+1)%3]
            assert a not in L;L[a]=b
        assert L and set(L)==set(L.values()) and next(a for a in e0 if a!=v)not in L
        a=min(L);b=a;S={a}
        while L[b] not in S:b=L[b];S.add(b)
        assert L[b]==a and S==set(L)
        C.append([-J[tuple(e0)],*[-z-1 for z in Z]])
    return top,C

if __name__=='__main__':
    D=read(sys.argv[1]); R=next(o for o in read(root/'triangle-pin-proofs.json')if o['mask']==410626)
    V,C=cnf(D,R,read(root/'core.json'))
    out=Path(sys.argv[2]);out.write_text(f'p cnf {V} {len(C)}\n'+''.join(' '.join(map(str,t))+' 0\n'for t in C))
    print('checked pins, one Kuratowski witness, 42 link cuts;',V,len(C))
