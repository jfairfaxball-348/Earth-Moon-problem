"""Necessary conditions for a split into two spherical triangulations."""
from itertools import combinations, product
from templates import build

def formula(m, cuts=(), labels=None):
    edges=sorted(build(m))
    edge={e:i+1 for i,e in enumerate(edges)}
    n=15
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
        # Two edges of the terminal square on each layer.
        for i,j in product(range(2),repeat=2):
            if i^j==layer:
                clauses.append([on(i,2+j)])
        # Each exterior component can meet only the two ends of one
        # matching edge of the terminal square on this layer.
        bit={i:variables+i-9 for i in range(10,15)}
        variables+=5
        for i,j in combinations(range(10,15),2):
            clauses.append([-on(i,j),-bit[i],bit[j]])
            clauses.append([-on(i,j),bit[i],-bit[j]])
        for a in range(4):
            kind=a if a<2 else (a-2)^layer
            for i in range(10,15):
                if (a,i) in edge:
                    clauses.append([-on(a,i), bit[i] if kind else -bit[i]])
    # Order the two triples of interchangeable vertices independently
    # by their four terminal edge bits on layer 0, lexicographically.
    for group in [(4,5,6),(7,8,9)]:
        for x,y in zip(group,group[1:]):
            for k in range(4):
                for signs in product((-1,1),repeat=k):
                    clauses.append([-edge[k,x],edge[k,y]]+
                                   [signs[j]*edge[j,z]for j in range(k)for z in (x,y)])
    return variables,clauses
