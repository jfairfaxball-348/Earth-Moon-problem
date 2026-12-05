"""Exact bipartition label profiles of a saturated spanning triangle-free shell."""
import argparse,collections,itertools as it,json,threading,time
from pathlib import Path
import networkx as nx
from pysat.solvers import Solver
from pysat.card import CardEnc,EncType
from pysat.formula import IDPool,CNF
def dump(f,x):Path(f).write_text(json.dumps(x,indent=2)+"\n")
def edge(u,v):return tuple(sorted((u,v)))
def gr(n,E):H=nx.Graph();H.add_nodes_from(range(n));H.add_edges_from(E);return H

def shell_banks(n,E,F):
    N=[set() for u in range(n)];C=[set() for u in range(n)]
    for u,v in E:N[u].add(v);N[v].add(u)
    for u,v in F:C[u].add(v);C[v].add(u)
    groups={}
    for u in range(n):groups.setdefault((frozenset({u,*N[u]}),frozenset(C[u])),[]).append(u)
    B=list(groups.values());D={u:i for i,A in enumerate(B) for u in A};T={}
    for i,v in enumerate(B):
      assert all(edge(a,b) in E-F for a,b in it.combinations(v,2))
      for j,w in enumerate(B[:i]):
        A={edge(a,b) for a in v for b in w}
        s=1 if A<=F else 2 if A<=E-F else 0
        if not s:assert not A&E
        T[j,i]=s
    return B,D,T

def choices(w):
    R=[(tuple([i]*w),1<<i) for i in range(4)]
    for a,b in it.combinations(range(4),2):
        if a^b==3:continue
        for t in range(1,w):R.append(((a,)*t+(b,)*(w-t),(1<<a)|(1<<b)))
    return R

def compatible(a,b,kind):
    if kind==1:return not a&b
    if kind==2:return not any(a>>x&1 and b>>(x^3)&1 for x in range(4))
    return True

def dirs(n,E,F,L):
    # Signature bit 0 determines whether it is allowed on red,
    # bit 1 determines whether it is allowed on blue.
    R=[set(),set()];A=[set(),set()];d=[[0]*n,[0]*n];forced=[]
    for u,v in E:
      x=L[u]^L[v];flags=x if (u,v) in F else 3^x
      if not flags:return None,'incompatible'
      for i in (0,1):
         if flags>>i&1:
            A[i].add((u,v))
            if (u,v) in F:d[i][u]+=1;d[i][v]+=1
      if flags!=3:R[int(flags==2)].add((u,v))
    q=2*n-4
    if any(len(R[i]&F)>q or len(A[i]&F)<q for i in (0,1)):return None,'shell_caps'
    if any(len(R[i])>3*n-6 or len(A[i])<len(E)-(3*n-6) for i in (0,1)):return None,'page_caps'
    if any(min(v)<2 for v in d):return None,'shell_degree'
    if any(not nx.check_planarity(gr(n,U))[0] for U in R):return None,'forced_nonplanar'
    return R,'ok'

def exact(n,E,F,R,seconds):
    I={e:i+1 for i,e in enumerate(sorted(E))};P=IDPool(start_from=len(I)+1);C=CNF()
    for i,Z in enumerate(R):
        C.extend([[(-1 if i else 1)*I[e]] for e in Z])
    def bound(L,k):
        L=list(L)
        if k<0:C.append([])
        elif k<len(L):C.extend(CardEnc.atmost(L,k,vpool=P,encoding=EncType.seqcounter).clauses)
    for z in (-1,1):
      bound((z*x for x in I.values()),3*n-6)
      bound((z*I[e] for e in F),2*n-4)
    lim=time.monotonic()+seconds;cuts=set();models=0
    with Solver(name='g4',bootstrap_with=C) as S:
      while time.monotonic()<lim-.03:
        t=threading.Timer(max(.04,lim-time.monotonic()),S.interrupt);t.daemon=True;t.start()
        try:q=S.solve_limited(expect_interrupt=True)
        finally:t.cancel();S.clear_interrupt()
        if q is None:break
        if q is False:return 'UNSAT',None,models
        M=set(S.get_model());U={e for e,x in I.items() if x in M};B=[U,E-U]
        W=[];models+=1
        for i,C0 in enumerate(B):
           p,K=nx.check_planarity(gr(n,C0),counterexample=True)
           if p:continue
           z=1 if i else -1
           L=tuple(sorted(z*I[edge(u,v)] for u,v in K.edges()))
           assert L not in cuts;cuts.add(L);W.append(L);S.add_clause(list(L))
        if not W:return 'PLANAR',B,models
    return 'UNKNOWN',None,models

def main():
 p=argparse.ArgumentParser();p.add_argument('graph');p.add_argument('shell');p.add_argument('--out',required=True)
 p.add_argument('--labels-only',action='store_true');p.add_argument('--seconds',type=float,default=75);p.add_argument('--case-seconds',type=float,default=1.1);a=p.parse_args()
 H=json.load(open(a.graph));n=H['n'];E={tuple(e) for e in H['edges']}
 Q=json.load(open(a.shell));Q=Q if isinstance(Q,list) else [Q]
 X=next(x['certificate'] for x in Q if x['input']==a.graph and x.get('certificate'))
 F={tuple(e) for e in X['edges']};V=set(X['vertices'])
 assert V==set(range(n)) and F<=E and len(F)==4*n-8 and not any(nx.triangles(gr(n,F)).values())
 D=Path(a.out);D.mkdir(exist_ok=True);end=time.monotonic()+a.seconds
 B,M,T=shell_banks(n,E,F);m=len(B);K=list(range(m));options={i:choices(len(U)) for i,U in enumerate(B)}
 # Independent flips of the red and blue bipartition labels
 # make one chosen vertex label 0; twins let us fix it in its bank.
 anchor=M[0];options[anchor]=[x for x in options[anchor] if x[1]&1]
 A={};st=collections.Counter();stop='finished';unresolved=[];S={}
 def put(z):
    dump(str(D/'status.json'),{'state':z,'stats':dict(st),'n':n,'m':len(E),'f':len(F),'banks':B,
      'unresolved':len(unresolved),'labels_only':a.labels_only,'scope':'all label profiles modulo shell-preserving bank permutations and page label flips'})
 def dfs(L):
    nonlocal stop
    if time.monotonic()>end-.2:stop='budget';return True
    if not L:
       st['complete_profiles']+=1
       P=[None]*n
       # Swapping pages interchanges signatures 1 and 2 and
       # keeps anchor label 0. Re-sort labels inside each twin
       # bank before choosing the canonical representative.
       C0=tuple(A[i][0] for i in K)
       def swap(c):return ((c&1)<<1)|((c&2)>>1)
       C1=tuple(tuple(sorted(map(swap,W))) for W in C0)
       if C0>C1:
          st['page_swap_alias']+=1
          return False
       for i,(Y,U) in enumerate(B0):
          for v,y in zip(U,A[i][0]):P[v]=y
       assert None not in P
       R,why=dirs(n,E,F,P)
       if R is None:st[why]+=1;return False
       st['necessary_survived']+=1
       if a.labels_only:
          unresolved.append(P);st['unchecked_profiles']+=1
          if st['necessary_survived']%50==0:put('running')
          return False
       z,W,m=exact(n,E,F,R,min(a.case_seconds,max(.06,end-time.monotonic()-.1)))
       st[z]+=1;st['planarity_models']+=m
       if W:
          dump(str(D/'candidate-0.json'),{'n':n,'edges_part1':sorted(W[0]),'edges_part2':sorted(W[1]),'colouring10':H['ten_certificate'],'source':a.graph});stop='candidate';return True
       if z=='UNKNOWN':unresolved.append(P)
       if st['necessary_survived']%10==0:put('running')
       return False
    i=min(L,key=lambda v:(len(S[v]),-sum(T[edge(v,j)]!=0 for j in K if j!=v),v))
    current=S[i]
    for r in current:
      A[i]=r;mem={v:S[v] for v in L if v!=i};bad=False
      for v,W in mem.items():
         if (kind:=T[edge(i,v)]):
            S[v]=[y for y in W if compatible(r[1],y[1],kind)]
            bad|=not S[v]
      if not bad and dfs([v for v in L if v!=i]):return True
      if bad:st['label_cut']+=1
      S.update(mem)
      A.pop(i)
      if time.monotonic()>end-.2:stop='budget';return True
    return False
 B0=list(enumerate(B));S={i:options[i] for i in K}
 dfs(K);put(stop)
 if unresolved:dump(str(D/'unresolved.json'),unresolved)
if __name__=='__main__':main()
