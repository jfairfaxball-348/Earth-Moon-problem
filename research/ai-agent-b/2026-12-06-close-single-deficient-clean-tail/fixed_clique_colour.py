"""Complete clique-preserving minimal 8-critical factors with two disjoint K7s."""
import argparse,collections,itertools,json
from pathlib import Path
I=tuple(range(7));J=tuple(range(7,14));c=14
E0=set(itertools.combinations(I,2))|set(itertools.combinations(J,2))

def comp(n,p=()):
    if not n:yield p;return
    for j in range(1,n+1):yield from comp(n-j,p+(j,))

def shape(s,counts):
    cuts=[0,*itertools.accumulate(s)]
    A=[range(cuts[i],cuts[i+1]) for i in range(len(s))]
    B=[range(cuts[i]+7,cuts[i+1]+7) for i in range(len(s))]
    AB={(u,v) for i,X in enumerate(A) for j,Y in enumerate(B) if j<i for u in X for v in Y}
    F=set()
    for X,Y,(a,b) in zip(A,B,counts):
        AB.update(itertools.product(X[:a],Y[:b]))
        F.update((v,c) for v in [*X[a:],*Y[b:]])
    return E0|AB|F

def colouring(E,deleted=None):
    W=tuple(i for i in range(15) if i!=deleted)
    anchors=J if deleted in I else I
    assert all(e in E for e in itertools.combinations(anchors,2))
    G={u:set() for u in W}
    for u,v in E:
       if u in G and v in G:G[u].add(v);G[v].add(u)
    D={u:sum(1<<j for j,v in enumerate(anchors) if v not in G[u]) for u in W if u not in anchors}
    C=[-1]*15
    for i,u in enumerate(anchors):C[u]=i
    def visit(D):
        if not D:return C.copy()
        v=min(D,key=lambda u:D[u].bit_count())
        A=D[v]
        while A:
           b=A&-A;A^=b;C[v]=b.bit_length()-1
           copy={u:k&~b if u in G[v] else k for u,k in D.items() if u!=v}
           if all(copy.values()):
              q=visit(copy)
              if q:return q
        C[v]=-1
    f=visit(D)
    if f:
       assert all(f[u]!=f[v] for u,v in E if deleted not in (u,v))
    return f

def actual_components(E):
    D={a:[b for b in I if (a,b+7) not in E] for a in I}
    # Copied fixed-label matching gives a directed graph on the row vertices.
    def match(prefix,free):
       if not free:return prefix
       a=len(prefix)
       for b in D[a]:
          if b in free:
             p=match(prefix+[b],free-{b})
             if p:return p
    p=match([],set(I))
    if p is None:return None
    A={i:{j for j in I if p[j] in D[i]} for i in I}
    R=[]
    for i in I:
        S={i};W=[i]
        while W:
           t=W.pop()
           for z in A[t]-S:S.add(z);W.append(z)
        R.append(S)
    todo=set(I);s=[]
    while todo:
        i=min(todo);S={j for j in R[i] if i in R[j]};todo-=S;s.append(S)
    return tuple(len(z) for z in s)

def census():
    R=[];T=collections.Counter()
    for s in comp(7):
       cost=sum(a*b for i,a in enumerate(s) for b in s[:i])
       if cost>11:continue
       for a in itertools.product(*(tuple((u,v) for u in range(z+1) for v in range(z+1-u)
                                      if (u==z or v>0) and (v==z or u>0)) for z in s)):
          E=shape(s,a);m=len(E)
          if not 55<=m<=60 or sum(u+v for u,v in a)>7:continue
          T['shapes']+=1
          C=actual_components(E)
          if C!=s:T['different_components']+=1;continue
          if colouring(E):T['7colourable']+=1;continue
          cv=[colouring(E,v) for v in range(15)]
          if not all(cv):T['not_vertexcritical']+=1;continue
          ce=[(e,colouring(E-{e})) for e in sorted(E-E0)]
          if any(not f for e,f in ce):T['not_relatively_edgecritical']+=1;continue
          T['factored_decks']+=1
          # Swapping A and B reverses the total order and exchanges holes.
          if (s,a)>(s[::-1],tuple((v,u) for u,v in a[::-1])):
             T['transpose_aliases']+=1;continue
          assert m==56+cost+sum(u*v-u-v for u,v in a)
          R.append(dict(sizes=s,holes=a,n=15,edges=sorted(E),m=m,vertex_deleted_7colours=cv,edge_deleted_7colours=ce))
    return dict(counts=T,rows=R)

if __name__=='__main__':
   p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args()
   q=census();a.out.write_text(json.dumps(q,indent=2)+'\n');print(q['counts']);print(collections.Counter((r['m'],len(r['sizes'])) for r in q['rows']))
