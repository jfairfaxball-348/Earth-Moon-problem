"""Finite arithmetic check for the eight-vertex list barrier at Euler slack two."""
from collections import Counter
from itertools import combinations

def compositions(n,s):
    if n==1:
        yield (s,)
        return
    for i in range(s+1):
        for w in compositions(n-1,s-i):
            yield (i,*w)

def packings(V,F):
    options=[Q for k in (2,3,4) for Q in combinations(V,k)
             if all(e in F for e in combinations(Q,2))]
    out=[]
    def walk(i,A,M):
        if A:out.append((tuple(A),M))
        for j in range(i,len(options)):
            X=options[j];Y=set(X)
            if not Y&M:
                walk(j+1,A+[X],M|Y)
    walk(0,[],set())
    return out

def hall_sizes(bounds):
    return all(x>=i for i,x in enumerate(sorted(bounds),1))

def two_star_certificate(V,F,e):
    """Every component with an edge is a star; high e occurs only at its centre."""
    todo=set(V);components=[]
    while todo:
        u=min(todo);todo.remove(u);Q=[u]
        for v in Q:
            W=todo&{b if a==v else a for a,b in F if v in (a,b)}
            todo.difference_update(W);Q.extend(sorted(W))
        if len(Q)==1:
            if e[u]!=3:return False
        else:components.append(set(Q))
    if len(components)!=2:return False
    for U in components:
        W=[e for e in F if set(e)<=U]
        if not any(all(u in f for f in W) and all(e[v]==3 for v in U-{u})
                   and 3<=e[u]<=7 for u in U):
            return False
    return True

def main():
    V=tuple(range(8));pairs=list(combinations(V,2));stats=Counter()
    # A nonempty missing-edge graph can be relabelled to miss (0,1).
    # Its degree excess vectors are still fully labelled.
    for s in range(1,7):
        for remaining in combinations(pairs[1:],s-1):
            F={pairs[0],*remaining}
            q=[sum(i in f for f in F) for i in V]
            B=packings(V,F)
            for used in range(7-s):
                for z in compositions(8,used):
                    e=[2+a+b for a,b in zip(q,z)]
                    stats['labelled_degree_vectors']+=1
                    for p in range(1,9):
                        possible=tuple(i for i in V if e[i]>=10-p)
                        if len(possible)<p:continue
                        assert p>=6
                        for Y in combinations(possible,p):
                            U=set(Y);stats[f'possible_hall_{p}']+=1
                            if any(W<=U and hall_sizes([9-e[i] for i in V if i not in W]+[
                                  9-sum(e[i] for i in Q)+(len(Q)-1)*(10-p) for Q in A])
                                   for A,W in B):
                                stats['resolved_by_list_sizes']+=1
                                continue
                            if p==7:
                                assert two_star_certificate(V,F,e),(F,e,Y)
                                stats['two_star_list_lemma']+=1
                            else:
                                assert p==8
                                assert 2 in e and set.intersection(*(set(g) for g in F)),(F,e,Y)
                                stats['root_singleton_and_clique']+=1
    print(dict(stats))
if __name__=='__main__':main()
