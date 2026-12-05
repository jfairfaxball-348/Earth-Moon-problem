"""Exact necessary quadrangulation model with fixed pair of shell bipartitions."""
import argparse,collections,itertools as it,json,threading,time
from pathlib import Path
import networkx as nx
from pysat.formula import CNFPlus,IDPool
from pysat.solvers import Solver
from saturated_shell_profiles import dirs
def dump(f,x):Path(f).write_text(json.dumps(x,indent=2)+"\n")
def edge(u,v):return tuple(sorted((u,v)))
def graph(n,E):H=nx.Graph();H.add_nodes_from(range(n));H.add_edges_from(E);return H

def make(n,E,F,col):
  Q={e:i+1 for i,e in enumerate(sorted(E))};I=IDPool(start_from=len(Q)+1);C=CNFPlus();X=E-F;absence=[]
  def bound(L,k):
      L=list(L)
      if k<0:C.append([])
      elif k<len(L):C.atmosts.append([L,k]);C.nv=max(C.nv,*map(abs,L))
  D={e:((col[e[0]]^col[e[1]])^(0 if e in F else 3)) for e in E}
  for e,a in D.items():
      if a==0:C.append([])
      elif a==1:C.append([Q[e]])
      elif a==2:C.append([-Q[e]])
  for j,z in enumerate((1,-1)):
      V={e for e in F if D[e]>>j&1}
      N=[set() for _ in range(n)]
      for u,v in V:N[u].add(v);N[v].add(u)
      P=collections.defaultdict(list);Z=collections.defaultdict(list)
      for u in range(n):
        for v,x in it.combinations(sorted(y for y in N[u] if y>u),2):
          for w in N[v]&N[x]:
             if w<=u:continue
             J=[edge(a,b) for a,b in ((u,v),(v,w),(w,x),(x,u))]
             s=I.id()
             for e in J:C.append([-s,z*Q[e]]);P[e].append(s)
             L=[]
             for e in (edge(u,w),edge(v,x)):
                if e in X and D[e]>>j&1:
                   w0=I.id();L.append(w0);Z[e].append(w0);C.append([-w0,s]);C.append([-w0,z*Q[e]])
             if len(L)==2:C.append([-L[0],-L[1]])
             b=I.id();absence.append(b)
             C.append([-s,*L,b]);C.append([-b,s])
             for w0 in L:C.append([-b,-w0])
      for e in V:
        a=z*Q[e];W=P[e];bound(W,2)
        if len(W)<2:C.append([-a])
        else:
            for k in range(len(W)):C.append([-a,*W[:k],*W[k+1:]])
      for e in X:
        if D[e]>>j&1:
           W=Z[e];C.append([-z*Q[e],*W]);bound(W,1)
      bound([z*Q[e] for e in F],2*n-4)
      bound([z*Q[e] for e in E],3*n-6)
      for u in range(n):
         L=[-z*Q[edge(u,v)] for v in N[u]];bound(L,len(L)-2)
  bound(absence,6*n-12-len(E))
  return C,Q

def check(n,E,F,col,seconds):
  C,Q=make(n,E,F,col);end=time.monotonic()+seconds;r=0
  with Solver(name='mc',bootstrap_with=C) as S:
   while time.monotonic()<end-.025:
    T=threading.Timer(max(.03,end-time.monotonic()),S.interrupt);T.daemon=True;T.start()
    try:z=S.solve_limited(expect_interrupt=True)
    finally:T.cancel();S.clear_interrupt()
    if z is False:return 'UNSAT',None,r
    if z is None:break
    r+=1;W=set(S.get_model());A={e for e,v in Q.items() if v in W};B=E-A;L=[]
    for i,X in enumerate((A,B)):
       ok,K=nx.check_planarity(graph(n,X),counterexample=True)
       if not ok:L.append([(-1 if i==0 else 1)*Q[edge(u,v)] for u,v in K.edges()])
    if not L:return 'PLANAR',(A,B),r
    for q in L:S.add_clause(q)
  return 'UNKNOWN',None,r

def main():
 p=argparse.ArgumentParser();p.add_argument('graph');p.add_argument('shell');p.add_argument('profiles');p.add_argument('--out',required=True)
 p.add_argument('--seconds',type=float,default=110);p.add_argument('--case-seconds',type=float,default=3);a=p.parse_args()
 h=json.load(open(a.graph));n=h['n'];E={tuple(e) for e in h['edges']}
 Z=json.load(open(a.shell));Z=Z if isinstance(Z,list) else [Z]
 F={tuple(e) for e in next(s['certificate']['edges'] for s in Z if s['input']==a.graph)}
 assert len(F)==4*n-8 and E>=F and not any(nx.triangles(graph(n,F)).values())
 P=json.load(open(a.profiles));D=Path(a.out);D.mkdir(exist_ok=True);end=time.monotonic()+a.seconds;R=[];st=collections.Counter()
 P0=json.load(open(Path(a.profiles).parent/'status.json'));assert len(P)==P0['unresolved']
 def put(z):dump(str(D/'status.json'),{'state':z,'stats':dict(st),'unresolved_input':len(P),'profile_source_exhaustive':P0['state']=='finished','rows':R})
 for i,x in enumerate(P):
    if time.monotonic()>end-1:put('budget');return
    assert dirs(n,E,F,x)[1]=='ok'
    q,M,r=check(n,E,F,x,min(a.case_seconds,end-time.monotonic()-.15));R.append({'id':i,'state':q,'models':r});st[q]+=1
    if M is not None:
       A,B=M;dump(str(D/'candidate-0.json'),{'n':n,'edges_part1':sorted(A),'edges_part2':sorted(B),'colouring10':h['ten_certificate'],'source':a.graph})
       put('candidate');return
    put('running')
 put('finished')
if __name__=='__main__':main()
