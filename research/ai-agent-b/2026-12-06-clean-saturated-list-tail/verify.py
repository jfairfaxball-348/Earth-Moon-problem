"""The saturated lists of an eight-vertex tail on 17 edges outside an old K7."""
import argparse,collections,itertools as it,json
from pathlib import Path
from fixed_clique_colour import colouring

def clique(S):return set(it.combinations(sorted(S),2))

def donors():
  for A,B,x,y in ((7,7,5,6),(7,8,5,5),(7,8,5,6),(7,13,5,0),(7,13,5,6)):
     support={u:({0,1,2,3,4} if u<13 else set()) for u in range(7,15)}
     for v,k,z in ((A,x,13),(B,y,14)):
        assert k not in support[v] and k not in support[z]
        support[v].add(k);support[z].add(k)
     h=clique(range(7))|clique(range(7,13))|{(A,13),(B,14)}|{(d,v) for v in support for d in range(7) if d not in support[v]}
     assert len(h)==60
     if colouring(h):raise AssertionError('bad degree lists unexpectedly colour')
     if any(not colouring(h,deleted=v) for v in range(7,15)):continue
     # For an old clique vertex deletion the other eight labels no longer
     # contain any fixed K7. Use independent exact search on all fourteen labels.
     if any(not colour_general(h,v,7) for v in range(7)):continue
     yield (17,A,B,x,y),h
  # K6 and K3 share just label 7. Their five- and two-colour lists
  # are disjoint because their common vertex has degree seven in J.
  support={v:({0,1,2,3,4} if v<13 else set()) for v in range(7,15)}
  for v in (7,13,14):support[v].update((5,6))
  h=clique(range(7))|clique(range(7,13))|clique((7,13,14))|{(d,v) for v in support for d in range(7) if d not in support[v]}
  assert len(h)==59 and not colouring(h)
  if all(colouring(h,v) for v in range(7,15)) and all(colour_general(h,v,7) for v in range(7)):
      yield (18,),h

def colour_general(E,v,k):
   A=set(range(15))-{v};G={u:set() for u in A}
   for x,y in E:
      if x in A and y in A:G[x].add(y);G[y].add(x)
   C={};D={u:(1<<k)-1 for u in A}
   def search(D,p):
      if not D:return bool(len(C)==len(A))
      u=min(D,key=lambda x:(D[x].bit_count(),-len(G[x]&D.keys()),x))
      X=D[u]&((1<<min(k,p+1))-1)
      while X:
          b=X&-X;X^=b;C[u]=b.bit_length()-1
          E={w:S&~b if w in G[u] else S for w,S in D.items() if w!=u}
          if all(E.values()) and search(E,max(p,b.bit_length())):return True
      C.pop(u,None)
      return False
   return search(D,0)

def census():
 S=collections.Counter();R=[]
 # (order minus one, edge count) for each complete or odd-cycle block.
 options={(h-1,h*(h-1)//2) for h in range(2,9)}|{(h-1,h) for h in (5,7)}
 signature=[]
 # Check all equality-case block signatures at e>=17 while m>=55.
 def block_sum(Q,o,e,chosen):
    if o==7:
       if 17<=e<=22:signature.append((e,chosen))
       return
    for j,(d,m) in enumerate(Q):
       if o+d<=7 and e+m<=22:block_sum(Q[j:],o+d,e+m,chosen+[(d,m)])
 block_sum(sorted(options),0,0,[])
 assert sorted(signature)==[(17,[(1,1),(1,1),(5,15)]),(18,[(2,3),(5,15)]),(22,[(1,1),(6,21)])]
 for source,H in donors():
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

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args()
 q=census();print(q['counts']);print(len(q['remaining']))
 W=json.loads(Path(__file__).with_name('palettes.json').read_text())
 assert len(W)==len(q['remaining'])
 for h,C in zip(q['remaining'],W):
    assert len(C)==h['n'] and all(type(x)==int and 0<=x<9 for x in C)
    assert all(C[u]!=C[v] for u,v in h['edges'])
 print(len(W),'explicit proper nine-colourings independently verified')
 a.out.write_text(json.dumps(q,indent=2)+'\n')
