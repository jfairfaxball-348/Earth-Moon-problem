"""Standard-library replay of a fixed anchored disk-and-chord envelope."""
import argparse,collections,gzip,itertools,json
from pathlib import Path

def edge(u,v):return (min(u,v),max(u,v))

def cycle_edges(S):return list(zip(S,S[1:]+S[:1]))

def reconstruct(n,L,faces,mask,anchor,dels,raw=False):
    assert 0<mask<1<<len(faces) and L<=set(itertools.combinations(range(n),2))
    owner={}; rot=collections.defaultdict(dict)
    for f,F in enumerate(faces):
        assert len(F)>=2 and all(0<=u<n for u in F)
        for x,(v,w) in zip(F[-1:]+F[:-1],cycle_edges(F)):
            assert (v,w) not in owner and x not in rot[v]
            owner[v,w]=f;rot[v][x]=w
    assert set(owner)=={e for u,v in L for e in ((u,v),(v,u))}
    def reached(start,step):
        S={start};todo=[start]
        while todo:
            for v in step(todo.pop()):
                if v not in S:S.add(v);todo.append(v)
        return S
    for v,R in rot.items():
        assert set(R)==set(R.values())
        assert len(reached(next(iter(R)),lambda x:[R[x]]))==len(R)
    Q=set(rot)
    while Q:
        V=reached(next(iter(Q)),lambda x:rot[x]);Q-=V
        m=sum(len(rot[x]) for x in V)//2
        f=sum(G[0] in V for G in faces)
        assert len(V)-m+f==2
    S={f for f in range(len(faces)) if (mask>>f)&1}
    A=collections.defaultdict(set);cut={};remove=set()
    for (u,v),i in owner.items():
        if i not in S:continue
        j=owner[v,u]
        if j in S:
            A[i].add(j);remove.add(edge(u,v))
        else:
            assert u not in cut
            cut[u]=v
    assert reached(next(iter(S)),lambda i:A[i])==S
    assert len(cut)>=3 and set(cut)==set(cut.values()) and anchor in cut
    C=[anchor];x=cut[anchor]
    while x!=anchor:
        assert x not in C
        C.append(x);x=cut[x]
    assert len(C)==len(cut) and remove==set(map(tuple,dels))
    remaining=[F for i,F in enumerate(faces) if i not in S and len(F)>=3 and len(set(F))==len(F)]
    if raw:return L-remove,remaining,C
    base=(L-remove)|{edge(anchor,n)}
    return base,remaining+[[anchor,n]+C]

def proof(q):
    assert q['state']=='closed'
    n=q['n'];k=q['target']
    assert k in (8,9)
    pages=[{tuple(e) for e in h} for h in q['old_pages']]
    if 'tree_seam_n' in q:
        c=q['tree_seam_n'];assert type(c)==int and 1<=c<=n-3
        t=n-c;G=[]
        for j in (0,1):
            A=q['anchors'][j];trees=q['trees'][j];assert A and len(A)==len(trees) and len(set(A))==len(A)
            B,R,C=reconstruct(t,pages[j],q['old_faces'][j],q['disk_masks'][j],min(A),q['deleted'][j],raw=True)
            i=C.index(min(C));C=C[i:]+C[:i];assert set(A)<=set(C)
            X={};used=set()
            def walk(u,entry):
                v,sons=entry
                assert type(v)==int and 0<=v<c and isinstance(sons,list)
                v+=t;assert v not in used;used.add(v)
                B.add(edge(u,v));seq=[v]
                for y in sons:seq.extend(walk(v,y))
                return seq+[u]
            for a,r in zip(A,trees):X[a]=walk(a,r)
            assert used==set(range(t,n))
            seam=[z for u in C for z in [u]+X.get(u,[])]
            G.append((B,R+[seam]))
    elif 'centre_edge_page' not in q:
        assert len(set(q['anchors']))==2
        G=[reconstruct(n-1,pages[j],q['old_faces'][j],q['disk_masks'][j],
                       q['anchors'][j],q['deleted'][j]) for j in (0,1)]
    else:
        t=n-2;g=q['centre_edge_page'];assert g in (0,1)
        G=[]
        for j in (0,1):
            A=q['anchors'][j];assert len(A)==1+(g!=j) and len(A)==len(set(A))
            B,R,C=reconstruct(t,pages[j],q['old_faces'][j],q['disk_masks'][j],
                            min(A),q['deleted'][j],raw=True)
            # Native doubled seams start at the canonical minimum boundary
            # vertex, regardless of where the new anchor occurs.
            u=C.index(min(C));C=C[u:]+C[:u]
            a=A[0]
            if j==g:
                B|={(a,t),(t,t+1)}
                X={a:[t,t+1,t,a]}
            else:
                b=A[1];assert b in C
                B|={(a,t),(b,t+1)}
                X={a:[t,a],b:[t+1,b]}
            seam=[v for u in C for v in [u]+X.get(u,[])]
            G.append((B,R+[seam]))
    P=[g[0] for g in G];F=[g[1] for g in G]
    E=P[0]|P[1]
    assert not P[0]&P[1] and all(P[i]==set(map(tuple,q['base'][i])) for i in (0,1))
    assert F==q['face_rosters']
    slots=[];bad=[];aliases=collections.defaultdict(list)
    for j,faces in enumerate(F):
        for W in faces:
            X=[]
            for a,b in itertools.combinations(range(len(W)),2):
                e=edge(W[a],W[b])
                if e[0]==e[1] or e in E:continue
                v=len(slots);slots.append(e);bad.append(1<<v);aliases[e].append(v)
                for c,d,u in X:
                    if c<a<d<b or a<c<b<d:
                       bad[v]|=1<<u;bad[u]|=1<<v
                X.append((a,b,v))
    for I in aliases.values():
        h=sum(1<<i for i in I)
        for i in I:bad[i]|=h
    H=set()
    for p in q['palettes']:
        assert len(p)==n and all(type(t)==int and 0<=t<k for t in p)
        assert all(p[u]!=p[v] for u,v in E)
        H.add(sum(1<<i for i,(u,v) in enumerate(slots) if p[u]==p[v]))
    nodes=0;memo=set()
    def possible(U,H):
        nonlocal nodes
        if not H:return True
        s=(U,H)
        if s in memo:return False
        memo.add(s);nodes+=1
        W=min((h&U for h in H),key=int.bit_count)
        while W:
            a=W&-W;W^=a
            if possible(U&~bad[a.bit_length()-1],tuple(h for h in H if not h&a)):return True
            U&=~a
        return False
    assert not possible((1<<len(slots))-1,tuple(sorted(H)))
    return n,len(E),len(slots),len(H),nodes

def main():
    p=argparse.ArgumentParser();p.add_argument('evidence',type=Path,nargs='+');a=p.parse_args()
    X=[0]*3
    for f in a.evidence:
        if f.suffix=='.gz':
            with gzip.open(f,'rt') as r:data=json.load(r)
        else:data=json.loads(f.read_text())
        for q in data if isinstance(data,list) else [data]:
            n,m,s,p,v=proof(q)
            X=[x+y for x,y in zip(X,(s,p,v))]
            print(q['index'],q['target'],n,m,s,p,v)
    print('total placements, palette cuts, replay nodes:',*X)
if __name__=='__main__':main()
