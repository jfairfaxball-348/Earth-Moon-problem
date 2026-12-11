"""Reconstruct finite master formulae from actual palette words and replay independent DRAT."""
from pathlib import Path
import argparse,json,itertools as I,subprocess,networkx as nx
from pysat.card import CardEnc
from pysat.solvers import Solver
D=json.loads(Path(__file__).with_name('certificate.json').read_text());z=D['base']
F={tuple(e)for p in z['pages']for e in p};assert len(F)==98 and z['apex']==19
B={e for e in F if 19 not in e};assert len(B)==79
def caps(J,l,top,m=None):
 C=[]
 entries=[(r,l,False)for r in J]
 if m is not None:entries.insert(0,(sum(J,[]),m,True))
 for q,k,up in entries:
  d=(CardEnc.atmost if up else CardEnc.atleast)(q,k,top_id=top);C+=d.clauses;top=max(top,d.nv)
 return C,top
def master(k,adj):
 L=20 if adj else 19;J=[list(range(1+j*L,1+(j+1)*L))for j in range(k)]
 C,top=caps(J,8,57 if k==2 and not adj else k*L,21 if adj else 25 if k==3 else None)
 if adj:
    C += [[p[19]]for p in J]
 else:
    C += [[p[u]for p in J]for u in range(L)]+[[J[0][0]]]
    if k==2:
        U=list(range(39,58))
        for a,b,t in zip(*J,U):
            C.extend([[-a,-b,t],[-t,a],[-t,b]])
        for a,b in I.combinations(U,2):C.append([-a,-b])
 return C,top,J
def run(k,adj,suffix):
 C,top,J=master(k,adj);E=F if adj else B;L=20 if adj else 19;h=9 if adj else 8
 for w in D['cases'][suffix]:
    assert len(w)==L and set(w)==set(range(h)) and all(w[u]!=w[v]for u,v in E)
    Q=[[u for u in range(L)if w[u]==i]for i in range(h)]
    if k==3:
       g=list(range(top+1,top+4));top+=3;C.append(g)
       C.extend([-g[j]]+[J[j][u]for u in p]for j in range(3)for p in Q)
    else:
       C.extend([J[0][u]for u in Q[i]]+[J[1][u]for u in Q[j]]for i,j in I.permutations(range(h),2))
 if not adj and k==2:
    Z=D['excluded'][suffix];assert len(Z)==2
    for a in Z:
       S=list(map(set,a['assignment']));assert len(S)==2 and all(len(p)>=8 for p in S)
       R=F|{(u,20+j)for j in range(2)for u in S[j]|{19}}
       cut=set(a['obstruction']['separator']);G=nx.Graph(R)
       assert len(R)==120 and len(cut)==3 and not all(G.has_edge(u,v)for u,v in I.combinations(cut,2))
       G.remove_nodes_from(cut);assert not nx.is_connected(G)
       # At 120 edges each layer must be a triangulation. Every 3-cut in one
       # planar triangulation is triangular, whereas this literal cut is not.
       C.append([-v if u in S[j]else v for j,vs in enumerate(J)for u,v in enumerate(vs)])
 if adj:
    for a in D['excluded'][suffix]:
       S=list(map(set,a['assignment']));assert len(S)==2 and all(len(p)>=8 for p in S)
       R=F|{(20,21)}|{(u,20+j)for j in range(2)for u in S[j]}
       K=a['obstruction']['vertices'];assert len(set(K))==9 and set(I.combinations(sorted(K),2))<=R
       C.append([-v if u in S[j]else v for j,vs in enumerate(J)for u,v in enumerate(vs)])
 with Solver(name='glucose4',bootstrap_with=C,with_proof=True)as s:
    ok=s.solve();print(suffix,"master",ok,flush=True);assert not ok
    P=s.get_proof();assert P
 d=O/f'{suffix}.cnf';p=O/f'{suffix}.drat'
 d.write_text(f'p cnf {max(abs(a)for w in C for a in w)} {len(C)}\n'+'\n'.join(' '.join(map(str,w))+' 0'for w in C)+'\n')
 p.write_text('\n'.join(P if P[-1].strip()=="0" else P+["0"])+'\n')
 q=subprocess.run([args.drat_checker,str(d),str(p),'-q'],capture_output=True,text=True,timeout=180)
 assert q.returncode==0 and 's VERIFIED' in q.stdout+q.stderr
 print(suffix,'VERIFIED',len(C),len(P))
if __name__=='__main__':
 parser=argparse.ArgumentParser()
 parser.add_argument('--out',type=Path,default=Path('small-extension-proofs'))
 parser.add_argument('--drat-checker',default='drat-trim')
 args=parser.parse_args();O=args.out;O.mkdir(exist_ok=True,parents=True)
 for k,a,s in [(2,False,'independent-pair'),(3,False,'independent-three'),(2,True,'adjacent-pair')]:
    run(k,a,s)
