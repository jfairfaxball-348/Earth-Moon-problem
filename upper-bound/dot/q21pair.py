from q21types import *
def block_edges(cols,at):
 return set(it.combinations(range(at,at+3),2))|{(i,at+j) for i in range(3) for j,c in enumerate(cols) if c>>i&1}
def pair_allowed(edge,A,B):
 R=[(0,1)] if edge==1 else [(0,1),(1,2)]
 fixed=set(R)|block_edges(A,3)|block_edges(B,6)
 cross=list(it.product(range(3,6),range(6,9)))
 # enumerate forbidden masks of cross edges completing any K4 or factor.
 cuts=set()
 for u in it.combinations(range(9),4):
  E=set(it.combinations(u,2))-fixed
  if E and E<=set(cross):cuts.add(sum(1<<i for i,p in enumerate(cross) if p in E))
 for part in parts(tuple(range(9))):
  E={p for t in part for p in it.combinations(sorted(t),2)}-fixed
  if E and E<=set(cross):cuts.add(sum(1<<i for i,p in enumerate(cross) if p in E))
 # any Q degree to one other block <=2
 for i in range(3):cuts.add(7<<(3*i));cuts.add((1+8+64)<<i)
 return [m for m in range(512) if all(m&c!=c for c in cuts)]
if __name__=='__main__':
 for edge,B in [(1,(1,1,0)),(2,(1,2,1))]:
  T=types(edge);M=list(multis(T,B));AA=set((i,j) for m in M for i,j in it.combinations(m,2))
  P={(i,j):pair_allowed(edge,T[i][0],T[j][0]) for i,j in AA}
  maxima={k:max(m.bit_count() for m in v) for k,v in P.items()}
  H=Counter(sum(maxima[i,j] for i,j in it.combinations(m,2)) for m in M)
  print(edge,'pairs',len(P),'upper histogram',H,'need',72+edge,'surv',sum(v for k,v in H.items() if k>=72+edge))
  print('zero max',[(i,j,maxima[i,j],len(P[i,j])) for i,j in P if T[i][1]==T[j][1]==(0,0,0)])
