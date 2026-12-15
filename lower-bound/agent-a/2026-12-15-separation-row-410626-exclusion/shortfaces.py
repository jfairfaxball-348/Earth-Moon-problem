"""Near-triangulation dart model for the two-page geometry of the 24-site rung."""
from pathlib import Path
import json,sys
def edge(a,b):return (a,b) if a<b else (b,a)
def walks(n,E,L=6):
    """All cyclically normalized oriented closed walks without repeated darts."""
    N=[[] for _ in range(n)]
    for a,b in E:N[a].append(b);N[b].append(a)
    def rec(W,D):
        a=W[0];v=W[-1]
        if len(W)>=3 and a in N[v] and (v,a) not in D:
            if W==min(W[i:]+W[:i]for i in range(len(W))):yield W
        if len(W)==L:return
        for u in N[v]:
            if u>=a and (v,u) not in D:
                yield from rec(W+(u,),D|{(v,u)})
    for a in range(n):yield from rec((a,),set())

def build(n,E,pins,cap):
    """Dense page 1 has at least |E|-cap edges. Returns DIMACS-style data."""
    d=3*n-6-(len(E)-cap);assert 0<=d<=3
    E=sorted(E);J={e:i+1 for i,e in enumerate(E)}
    F=list(walks(n,E,3+d));I={w:len(E)+j+1 for j,w in enumerate(F)}
    V={t:[]for a,b in E for t in ((a,b),(b,a))};clauses=[]
    for w in F:
        z=I[w];D=list(zip(w,w[1:]+w[:1]))
        for f in {J[edge(a,b)]for a,b in D}:clauses.append((-z,f))
        for t in D:V[t].append(z)
    for (a,b),L in V.items():clauses.append(tuple([-J[edge(a,b)],*L]))
    cards=[(L,1)for L in V.values()]
    cards.append(([J[e]for e in E]+[I[w]for w in F for _ in range(len(w)-3)],3*n-6))
    cards.append(([-i for i in J.values()],cap))
    clauses.extend((J[e],)for e in pins)
    return dict(n=n,edges=E,faces=F,clauses=clauses,cards=cards,V=V,I=I,J=J)

def test(m,ownership,rot):
    J=m['J'];I=m['I'];P=set(ownership)
    D={(a,b)for a,row in enumerate(rot)for b in row}
    assert D=={d for a,b in P for d in ((a,b),(b,a))}
    values={J[e]for e in P};selected=[]
    while D:
        a,b=z=min(D); w=[]
        while (a,b) in D:
            D.remove((a,b));w.append(a);a,b=b,rot[b][(rot[b].index(a)+1)%len(rot[b])]
        assert (a,b)==z
        t=tuple(w);t=min(t[i:]+t[:i]for i in range(len(t)))
        selected.append(t);values.add(I[t])
    lit=lambda j:(j>0)==(abs(j)in values)
    assert all(any(map(lit,C))for C in m['clauses'])
    assert all(sum(map(lit,L))<=k for L,k in m['cards'])
    return selected

def realize_rotation(n,P,faces):
    """Lift selected directed faces, rejecting split links and non-spherical components."""
    P=set(P);W={(a,b)for u,v in P for a,b in [(u,v),(v,u)]}
    links=[{}for _ in range(n)]
    for face in faces:
        assert len(face)>=3
        for a,b,c in zip(face[-1:]+face[:-1],face,face[1:]+face[:1]):
            assert (a,b) in W
            W.remove((a,b));links[b][a]=c
    assert not W
    rot=[]
    for link in links:
        R=[]
        if link:
            a=min(link);b=a
            while b not in R:R.append(b);b=link[b]
            assert b==a and len(R)==len(link)
        rot.append(R)
    left=set(range(n));nf={}
    while left:
        W=[min(left)];left.remove(W[0])
        for u in W:
            for v in rot[u]:
                if v in left:left.remove(v);W.append(v)
        if len(W)==1:continue
        S=set(W);m=sum(len(rot[v])for v in W)//2
        assert len(W)-m+sum(f[0] in S for f in faces)==2
    return rot

def plain_input(f):
    s=json.loads(Path(f).read_text())
    return s['n'],set(map(tuple,s['edges']))
if __name__=='__main__':
    n,E=plain_input(sys.argv[1]);seed=json.loads(Path(sys.argv[2]).read_text())
    # Face replay controls are scoped to the 63/64-edge literal pages only.
    for s in seed:
        P=set(map(tuple,s['pages'][1]));m=build(n,E,set(map(tuple,s['pins'])),len(E)-len(P))
        F=test(m,P,s['rot'][1]);realize_rotation(n,P,F)
        print(s['cut'][1],len(P),'edges, faces',[(l,sum(len(w)==l for w in F))for l in (3,4,5,6)],'candidate walks',len(m['faces']))
