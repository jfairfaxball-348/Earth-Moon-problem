"""Build complete labelled three-fill orbit decks from abstract incidence patterns."""
import argparse,json,itertools as it,math,subprocess,tempfile,time
from pathlib import Path
import networkx as nx
def collapse(G):
    classes={}
    for v in sorted(G):classes.setdefault(frozenset([v,*G[v]]),[]).append(v)
    B=list(classes.values());D={u:i for i,L in enumerate(B) for u in L}
    Q=nx.Graph();Q.add_nodes_from(range(len(B)))
    Q.add_edges_from((D[u],D[v]) for u,v in G.edges if D[u]!=D[v])
    return Q,B


def edge(u,v):return (u,v) if u<v else (v,u)

def rgs(n,p=()):
 if not n:yield p;return
 for j in range(1+max(p,default=-1)+1):
    yield from rgs(n-1,(*p,j))

def normalize(M,r):
 a=tuple(sorted(M[:r]));b=tuple(sorted(M[r:]));return a+b

def patterns(r):
 W=set()
 for p in rgs(6):
    e=[edge(p[i],p[i+1]) for i in (0,2,4)]
    if any(a==b for a,b in e) or len(set(e[:r]))!=r or len(set(e[r:]))!=3-r:continue
    m=max(p)+1
    P=it.permutations(range(m))
    z=min(normalize([edge(g[u],g[v]) for u,v in e],r) for g in P)
    W.add(z)
 R=[]
 for U in sorted(W):
    m=max(v for e in U for v in e)+1
    A=[g for g in it.permutations(range(m)) if normalize([edge(g[u],g[v]) for u,v in U],r)==U]
    assert A
    R.append((m,U,A))
 return R

def main():
 p=argparse.ArgumentParser();p.add_argument('input');p.add_argument('--out',required=True)
 p.add_argument('--seconds',type=int,default=125);p.add_argument('--burnside')
 a=p.parse_args();H=json.load(open(a.input));n=H['n'];E={tuple(e) for e in H['edges']}
 assert len(E)==6*n-15
 G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(E);Q,B=collapse(G)
 nx.set_node_attributes(Q,{i:len(w) for i,w in enumerate(B)},'size')
 b=len(B);J=list(nx.algorithms.isomorphism.GraphMatcher(Q,Q,node_match=lambda a,b:a['size']==b['size']).isomorphisms_iter())
 R=[(m,r,U,A) for r in (0,1) for m,U,A in patterns(r)]
 P=Path(a.out);P.parent.mkdir(exist_ok=True,parents=True)
 t=time.monotonic();M=math.comb(n,2);expected=[math.comb(M,3),M*math.comb(M,2)-len(E)*(M-1)]
 with tempfile.TemporaryDirectory() as d:
    src=Path(d)/'in';out=Path(d)/'out';err=Path(d)/'err'
    src.write_text('\n'.join([f'{b} {len(J)}']+
     [' '.join(map(str,[len(u),*u])) for u in B]+
     [' '.join(str(g[i]) for i in range(b)) for g in J]+
     [' '.join(str(int(i==j or Q.has_edge(i,j))) for j in range(b)) for i in range(b)]+
     [str(len(R))]+[
      (f'{r} {m} {r} 3 {len(A)}\n'+' '.join(str(v) for e in U for v in e)+'\n'+'\n'.join(' '.join(map(str,g)) for g in A))
      for m,r,U,A in R])+'\n')
    exe=Path(__file__).with_name('fast_fill_pattern_orbits').resolve()
    with src.open() as fi,out.open('w') as fo,err.open('w') as fe:
       q=subprocess.run([str(exe)],stdin=fi,stdout=fo,stderr=fe,timeout=a.seconds)
    if q.returncode:raise RuntimeError(err.read_text())
    K=[0,0];V=[0,0];old=-1;uids=[set(),set()];tmp=P.with_suffix(P.suffix+'.tmp')
    with tmp.open('w') as f:
       f.write('{"d":3,"n":'+str(n)+',"pairs":{')
       for l in out.open():
          m,w,*L=map(int,l.split());assert m in (0,1) and w>0 and len(L)==6
          e=[tuple(L[k:k+2]) for k in (0,2,4)]
          U=(tuple(sorted(e[:m])),tuple(sorted(e[m:])))
          assert all(0<=x<y<n for x,y in e) and U not in uids[m]
          assert len(set(U[1]))==3-m and not set(U[0])&set(U[1])&E
          if m!=old:
             assert m==old+1
             if old>=0:f.write('],')
             f.write('"' + ('03' if m==0 else '12') + '":[')
             old=m
          if K[m]>0:f.write(',')
          f.write(json.dumps({'fills':U,'weight':w},separators=(',',':')))
          K[m]+=1;V[m]+=w;uids[m].add(U)
       assert old==1
       f.write(']},"bank_sizes":'+json.dumps(list(map(len,B)))+',"q_automorphisms":'+str(len(J))+'}\n')
    assert V==expected,(V,expected)
    if a.burnside:
       x=json.load(open(a.burnside));row=x[0] if isinstance(x,list) and len(x)==1 else x
       assert row['input']==a.input and K==[row['three_blue'],row['one_red_two_blue']],(K,row)
    tmp.replace(P)
 print({'pattern_counts':[len(patterns(r)) for r in (0,1)],'orbit_counts':K,'labelled':V,'seconds':round(time.monotonic()-t,3)},flush=True)
if __name__=='__main__':main()
