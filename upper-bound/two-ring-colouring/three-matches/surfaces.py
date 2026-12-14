"""Necessary conditions for a split into two spherical triangulations."""
from itertools import combinations, product
from matrices import build
from itertools import permutations

def formula(m, cuts=(), labels=None):
    edges=sorted(build(m))
    edge={e:i+1 for i,e in enumerate(edges)}
    n=13
    triples=[t for t in combinations(range(n),3) if all(e in edge for e in combinations(t,2))]
    clauses=[]
    variables=len(edges)
    for layer in [0,1]:
        def on(a,b):
            return (1-2*layer)*edge[tuple(sorted((a,b)))]
        face={}
        for t in triples:
            variables+=1
            face[t]=variables
            for a,b in combinations(t,2):
                clauses.append([-face[t],on(a,b)])
        if labels is not None:
            labels.append(face)
        for l,a,cycle in cuts:
            assert l in (0,1) and len(cycle)>=3 and len(set(cycle))==len(cycle)
            if l!=layer:
                continue
            assert 0<=a<n and a not in cycle
            fs=[face[tuple(sorted((a,b,c)))] for b,c in zip(cycle,cycle[1:]+cycle[:1])]
            for v in range(n):
                if v not in cycle and tuple(sorted((a,v))) in edge:
                    clauses.append([-f for f in fs]+[-on(a,v)])
        for a,b in edges:
            faces=[face[t] for t in triples if a in t and b in t]
            # A present edge belongs to exactly two facial triangles.
            for i in range(len(faces)):
                clauses.append([-on(a,b)]+faces[:i]+faces[i+1:])
            if len(faces)<2:
                clauses.append([-on(a,b)])
            for x,y,z in combinations(faces,3):
                clauses.append([-x,-y,-z])
        for a in range(n):
            neighbors=sorted(i for i in range(n) if tuple(sorted((a,i))) in edge)
            for pair in combinations(neighbors,2):
                clauses.append([on(a,i) for i in neighbors if i not in pair])
        # Every triangle of three faces around a vertex is the entire link
        # of that vertex. Any further neighbour is forbidden on this layer.
        for a in range(n):
            nbr=[i for i in range(n) if tuple(sorted((a,i))) in edge]
            for t in combinations(nbr,3):
                fs=[tuple(sorted((a,i,j)))for i,j in combinations(t,2)]
                if not all(f in face for f in fs):
                    continue
                for v in nbr:
                    if v not in t:
                        clauses.append([-face[f] for f in fs]+[-on(a,v)])
        # In a nine-set missing a single edge, a monochromatic detour
        # through private vertices would supply that edge by contraction.
        for old in combinations(range(n),9):
            missing=set(combinations(old,2))-set(edges)
            if len(missing)!=1:
                continue
            a,b=next(iter(missing))
            for count in range(1,5):
                for interior in permutations(sorted(set(range(n))-set(old)),count):
                    seq=(a,)+interior+(b,)
                    path=[tuple(sorted(e)) for e in zip(seq,seq[1:])]
                    if all(e in edge for e in path):
                        clauses.append([-on(*e)for e in path])
    # Break the layer swap, then sort the twins by their adjacencies
    # to a set of vertices that are fixed by the twin permutations.
    clauses.append([edge[0,3]])
    def lex(group,columns):
        for x,y in zip(group,group[1:]):
            for k,v in enumerate(columns):
                for signs in product((-1,1),repeat=k):
                    clauses.append([-edge[tuple(sorted((v,x)))],edge[tuple(sorted((v,y)))]]+
                                   [signs[j]*edge[tuple(sorted((columns[j],z)))]for j in range(k)for z in (x,y)])
    lex(list(range(4,9)),[0,1,2,3,9])
    for i in range(4):
        group=list(range(10+sum(m[:i]),10+sum(m[:i+1])))
        lex(group,list(range(4,9)))
    return variables,clauses
