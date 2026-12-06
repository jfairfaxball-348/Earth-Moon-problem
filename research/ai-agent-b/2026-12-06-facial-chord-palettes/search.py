"""Exact colour search within fixed noncrossing facial chord envelopes."""
import argparse,collections,itertools as it,json,random,time
from pathlib import Path
import networkx as nx
from pysat.card import CardEnc,EncType
from pysat.solvers import Solver
from graph_9_colour_replay import cnf
from search_varied import dump,edge

def graph(n,E,r=None):
 G=nx.Graph();G.add_nodes_from(range(n));W=sorted(E)
 if r:r.shuffle(W)
 G.add_edges_from(W);return G

def faces(n,E,r):
 y,P=nx.check_planarity(graph(n,E,r));assert y
 R=[];U=set()
 for u,v in P.edges():
    if (u,v) in U:continue
    W=tuple(P.traverse_face(u,v,U))
    if len(W)>=3 and len(set(W))==len(W):R.append(W)
 return R

def layout(n,P,r):
 F=[faces(n,E,r) for E in P]
 return F

def optional(n,P,F):
 E=P[0]|P[1];V={};W=[];C=[];slots=collections.defaultdict(list)
 for j in (0,1):
    for k,S in enumerate(F[j]):
       X={}
       for a,b in it.combinations(range(len(S)),2):
          e=edge(S[a],S[b])
          if e in E:continue
          i=len(W)+1;W.append((j,k,e));V[i]=(j,e);X[a,b]=i;slots[e].append(i)
       for (a,b),u in X.items():
          for (c,d),v in X.items():
             if a<c<b<d or c<a<d<b:
                if u<v:C.append([-u,-v])
 for W0 in slots.values():
    C.extend([-u,-v] for u,v in it.combinations(W0,2))
 return V,C,slots

def model8(F,I,D,edges,A,T,k=9):
    if time.monotonic()>T-.02:return None,None
    D.conf_budget(19000);s=D.solve_limited(assumptions=A)
    if s is not True:return s,None
    W=set(D.get_model());n=len(I)//k
    p=[next(j for j in range(k) if I[u,j] in W) for u in range(n)]
    assert all(p[u]!=p[v] for u,v in edges)
    return s,p

def envelope(n,P,F,T,seed_palette=None):
    V,C,slots=optional(n,P,F);E=P[0]|P[1]
    K=collections.Counter(drawable=len(slots),placements=len(V),clauses=len(C))
    if not slots:
       if seed_palette:return 'no_chords',K,None,[]
       F0,I=cnf(n,E,9,pivot=False)
       with Solver(name='cadical195',bootstrap_with=F0.clauses) as D:
          s,q=model8(F0,I,D,E,[],T)
       if s is False:return 'planar-non9-reserve',K,P,[]
       if s is None:return 'colour_unknown',K,P,[]
       return 'no_chords',K,None,[q]
    F0,I=cnf(n,E,9,pivot=False);J={e:F0.nv+i+1 for i,e in enumerate(sorted(slots))}
    F0.extend([-w,-I[u,l],-I[v,l]] for (u,v),w in J.items() for l in range(9))
    log=[];seen=set();upper=0
    with Solver(name='cadical195',bootstrap_with=C) as M,Solver(name='cadical195',bootstrap_with=F0.clauses) as D:
      def paint(p):
          assert len(p)==n and all(p[u]!=p[v] for u,v in E)
          W=tuple(v for v,(_,e) in V.items() if p[e[0]]==p[e[1]])
          if W in seen:return
          seen.add(W);M.add_clause(list(W));log.append(p);K['palettes']+=1
      if seed_palette:paint(seed_palette)
      while time.monotonic()<T-.1:
          M.conf_budget(10000);z=M.solve_limited()
          if z is None:K['master_unknown']+=1;continue
          if z is False:return 'closed',K,None,log
          K['models']+=1
          X=set(M.get_model());U=[P[0].copy(),P[1].copy()]
          for v,(j,e) in V.items():
             if v in X:U[j].add(e)
          W=U[0]|U[1];K['max_edges']=max(K['max_edges'],len(W));s,p=model8(F0,I,D,W,[a if e in W else -a for e,a in J.items()],T)
          if s is True:
             paint(p)
          elif s is None:
             K['nine_unknown']+=1;return 'colour_unknown',K,U,log
          else:
             assert not U[0]&U[1] and all(nx.check_planarity(graph(n,L))[0] for L in U)
             return 'planar-non9-reserve',K,U,log
    return 'budget',K,None,log

def starts(q,r,T):
 n=q.get('n',q.get('num_vertices'))
 P=[{edge(*e) for e in q[f'edges_part{i}']} for i in (1,2)]
 assert not P[0]&P[1] and all(nx.check_planarity(graph(n,E))[0] for E in P)
 E=P[0]|P[1];F,I=cnf(n,E,9,pivot=False)
 with Solver(name='cadical195',bootstrap_with=F.clauses) as S:
    v,p=model8(F,I,S,E,[],T)
    if v is not True:return None
 return n,P,p

def transfer(n,P,r,count):
    for _ in range(count):
       j=r.randrange(2);Q=P[1-j];w=list(P[j]);r.shuffle(w)
       for a in w[:9]:
          if nx.check_planarity(graph(n,Q|{a}))[0]:
             P[j].remove(a);Q.add(a);break

def grow(n,P,r):
    F=layout(n,P,r)
    if not F[0] or not F[1]:return None
    pool=[]
    for u in r.sample(F[0],min(14,len(F[0]))):
       for v in r.sample(F[1],min(14,len(F[1]))):
          x,y=set(u),set(v)
          z=len(x|y)+r.random()*2
          pool.append((z,x,y))
    for z,A,B in sorted(pool,key=lambda q:q[0],reverse=True)[:10]:
       T=A&B;A=A-T;B=B-T
       for u in sorted(T):(A if len(A)<len(B) else B).add(u)
       if min(len(A),len(B))<2:continue
       # Sometimes retain rather than triangulate the two wider faces.
       for W in (A,B):
          if len(W)>3 and r.random()<.45:W.remove(r.choice(sorted(W)))
       return [P[0]|{(u,n) for u in A},P[1]|{(u,n) for u in B}]
    return None

def main():
 p=argparse.ArgumentParser();p.add_argument('inputs',nargs='+',type=Path);p.add_argument('--out',type=Path,required=True)
 p.add_argument('--seconds',type=float,default=360);p.add_argument('--scope',type=float,default=2.6);p.add_argument('--seed',type=int,default=202612060523)
 a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True);t=time.monotonic();T=t+min(a.seconds,245);r=random.Random(a.seed);stats=collections.Counter();Q=[];results=[];seen=set()
 def save(s):dump(str(a.out/'status.json'),dict(state=s,elapsed=time.monotonic()-t,counts=dict(stats),scopes=results))
 for f in a.inputs:
    h=starts(json.loads(f.read_text()),r,min(T,time.monotonic()+2))
    if h:Q.append((str(f),*h))
    else:stats['initial_unknown']+=1
 if not Q:save('no-host');return
 for it0 in it.count():
    if time.monotonic()>T-.55:break
    name,n,P0,p0=Q[it0%len(Q)];P=[L.copy() for L in P0];reserve=None
    if it0>=len(Q):
       transfer(n,P,r,r.randrange(0,12))
       if r.random()<.57:
          for _ in range(r.randrange(1,1+r.choice((3,7,22)))):
             h=grow(n,P,r)
             if not h:break
             P=h;n+=1
       if len(p0)!=n:p0=None
    F=layout(n,P,r);k=(n,tuple(sorted(P[0])),tuple(sorted(P[1])),tuple(tuple(sorted(A)) for A in F))
    if k in seen:stats['aliases']+=1;continue
    seen.add(k)
    s,z,R,W=envelope(n,P,F,min(T-.18,time.monotonic()+a.scope),p0);stats[s]+=1
    stats.update({'total_'+a:b for a,b in z.items() if a in ('palettes','models','nine_unknown','master_unknown')})
    idx=len(results);d=dict(index=idx,source=name,n=n,size=len(P[0]|P[1]),state=s,stats=dict(z))
    results.append(d)
    if s=='closed':
       if stats[s]<=40 or stats[s]%20==0:dump(str(a.out/f'closed-{idx}.json'),dict(**d,base=[sorted(X) for X in P],face_rosters=F,palettes=W))
    if s=='planar-non9-reserve':
       dump(str(a.out/'planar-non9-reserve.json'),dict(**d,edges_part1=sorted(R[0]),edges_part2=sorted(R[1])))
       save(s);print(d,flush=True);return
    if s=='colour_unknown' and stats[s]<=20:
       dump(str(a.out/f'unknown-{idx}.json'),dict(**d,edges_part1=sorted(R[0]),edges_part2=sorted(R[1])))
    if idx%15==0:save('running');print(d,flush=True)
 save('budget');print(dict(stats),flush=True)
if __name__=='__main__':main()
