import collections,itertools as it
from tail_support import clique

def census(d):
 S=collections.Counter();R=[]
 for source,H in d:
   E=H|{(u,15) for u in range(15)}; budget=60-len(H)
   for deleted in sorted(E):
      X=E-{deleted};N={u:frozenset(v for v in range(16) if tuple(sorted((u,v))) in X) for u in range(16)}
      I=[]
      def extend(S,C):
          if S:
             M=frozenset(S);Q=frozenset().union(*(N[w] for w in M));cost=len(Q)-len(S)-5
             assert cost>=0
             if cost<=budget:I.append((M,Q,cost))
          for j,u in enumerate(C):extend(S+[u],[w for w in C[j+1:] if w not in N[u]])
      def large(S,C,N,q):
          if len(S)==q:yield S;return
          for j,u in enumerate(C):
             if len(S)+len(C)-j<q:break
             yield from large(S+[u],[w for w in C[j+1:] if w in N[u]],N,q)
      K=list(map(set,large([],list(range(16)),N,8)))
      extend([],list(range(16)))
      def visit(i,active,steps,b):
          S['group_covers']+=1
          if any(len(k&active)<2 for k in K):S['retained_K8']+=1
          else:
             binE=X|{(u,16) for u in range(16) if u not in active}
             for j,t in enumerate(steps,17):
                 binE.add((16,j));binE.update((u,j) for u in I[t][1])
             n=17+len(steps)
             assert len(binE)==6*n-12-b
             N2={i:set() for i in range(n)}
             for u,v in binE:N2[u].add(v);N2[v].add(u)
             J=next(large([],list(range(n)),N2,9),None)
             if J:S['other_K9']+=1
             else:R.append(dict(source=source,n=n,deleted=deleted,groups=[sorted(I[t][0]) for t in steps],edges=sorted(binE)))
          for j in range(i,len(I)):
             if not I[j][0]&active and I[j][2]<=b:visit(j+1,active|I[j][0],steps+[j],b-I[j][2])
      visit(0,frozenset(),[],budget)
   S['8critical_factors']+=1
 return dict(counts=S,remaining=R)

