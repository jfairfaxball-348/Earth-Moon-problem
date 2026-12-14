"""Exact matching-switch CNF with existential Tutte–Berge barrier, and proof logging."""
import itertools as I, json,sys,time,gzip
from pathlib import Path
from pysat.card import CardEnc
from pysat.solvers import Cadical195

ROOT=Path(__file__).resolve().parent
def edge(u,v):return tuple(sorted((u,v)))
def pairs(U):return list(I.combinations(sorted(U),2))
def build(n,s):
    N=n-1;V=range(N);p,q=N-2,N-1;k=n-10;odd=19-n+s
    ix={z:i+1 for i,z in enumerate(pairs(V))};v=len(ix);C=[]
    def new():
        nonlocal v
        v+=1;return v
    def card(L,b,atleast=False):
        nonlocal v
        if b<=0 and atleast:return
        if b>=len(L) and not atleast:return
        if b<0 or b>len(L):C.append([]);return
        t=(CardEnc.atleast if atleast else CardEnc.atmost)(L,b,top_id=v);v=max(v,t.nv);C.extend(t.clauses)
    def eq(L,b):card(L,b);card(L,b,True)
    C.append([-ix[p,q]])
    for U in I.combinations(V,3):C.append([-ix[z]for z in pairs(U)])
    for U in I.combinations(V,8):
        if p not in U or q not in U:C.append([ix[z]for z in pairs(U)])
    card(list(ix.values()),len(ix)+n-3-(6*n-12),True)
    # Logically redundant degree constraints from the independent neighbourhood.
    for u in V:
        L=[ix[edge(u,w)]for w in V if w!=u]
        card(L,7 if u in (p,q) else 8)
        if u not in (p,q):
            z=len(C);card(L,7);C[z:]=[[ix[edge(u,p)],*w]for w in C[z:]]
            z=len(C);card(L,7);C[z:]=[[ix[edge(u,q)],*w]for w in C[z:]]
    # A k-matching certifies the lower bound.
    H={z:new()for z in ix}
    for z,j in H.items():C.append([-j,ix[z]])
    for u in V:card([j for z,j in H.items()if u in z],1)
    card(list(H.values()),k,True)
    # Bucket 0 is the barrier, 1..odd are pairwise anticomplete odd buckets,
    # and the last bucket groups all even components. Bucket 0 has size s.
    B=[[new()for _ in range(odd+2)]for _ in V]
    for L in B:C.append(L.copy());card(L,1)
    eq([b[0]for b in B],s)
    for (u,w),a in ix.items():
        for j in range(1,odd+2):
            for l in range(1,odd+2):
                if j!=l:C.append([-a,-B[u][j],-B[w][l]])
    for j in range(1,odd+2):
        a=B[0][j]
        for w in V[1:]:
            b=B[w][j];c=new()
            C.extend([[-a,-b,-c],[a,b,-c],[a,-b,c],[-a,b,c]])
            a=c
        C.append([a if j<=odd else -a])
    # Odd buckets can be renamed in increasing order of least member.
    for j in range(1,odd):
        for u in V:C.append([-B[u][j+1],*(B[w][j]for w in range(u))])
    # Adjacent transposition lex leaders on ordinary vertices; exact on graphs up to
    # possible remaining symmetric labels, removable without changing SAT existence.
    for u in range(N-3):
        w=u+1;prev=None
        for z,i in ix.items():
            a,b=(w if t==u else u if t==w else t for t in z)
            j=ix[edge(a,b)]
            if j==i:continue
            pre=[-prev] if prev else []
            C.append(pre+[-i,j])
            k0=new();C.extend([pre+[i,j,k0],pre+[-i,-j,k0]])
            prev=k0
    return v,C,ix,H,B

def case(n,s,secs):
    v,C,ix,H,B=build(n,s)
    if [] in C:
        # Keep the DIMACS empty clause in the proof input; add it outside bootstrap.
        clauses=[c for c in C if c]
    else:clauses=C
    with Cadical195(bootstrap_with=clauses,with_proof=True) as sat:
        if [] in C:sat.add_clause([])
        limit=time.monotonic()+secs
        while time.monotonic()<limit:
            sat.conf_budget(12000);r=sat.solve_limited()
            if r is None:continue
            name=f'combinatorics-{n}-{s}'
            if not r:
                proof=sat.get_proof() or []
                if not proof or proof[-1].strip()!='0':proof.append('0')
                with gzip.open(ROOT/(name+'.cnf.gz'),'wt') as f:
                    f.write(f'p cnf {v} {len(C)}\n')
                    f.writelines(' '.join(map(str,c))+' 0\n' for c in C)
                with gzip.open(ROOT/(name+'.drat.gz'),'wt') as f:f.write('\n'.join(proof)+'\n')
                return 'UNSAT',None
            m=set(sat.get_model());x=n-1;p,q=n-3,n-2
            F0={e for e,i in ix.items()if i in m}; F=F0|{edge(x,p),edge(x,q)}
            E=set(pairs(range(n)))-F;S=[u for u,b in enumerate(B)if b[0] in m]
            K=[e for e,i in H.items()if i in m]
            words=[]
            # Each nonspoke matching gives the old nine-word; legal full nine-words
            # (sometimes only one anchor) are independent of the planted matching.
            import networkx as nx
            for a in (p,q):
                U=set(range(n))-{x,a};g=nx.Graph();g.add_nodes_from(U);g.add_edges_from(z for z in F0 if a not in z)
                A=nx.max_weight_matching(g,maxcardinality=True)
                if len(A)!=n-10:continue
                D=[(x,a),*A];W=set(range(n))-{u for z in D for u in z};D.extend((u,)for u in W)
                w=[-1]*n
                for i,L in enumerate(D):
                    for u in L:w[u]=i
                assert len(D)==9 and all(w[u]!=w[v]for u,v in E);words.append(w)
            d=dict(n=n,edges=sorted(E),center=x,anchors=[p,q],status='CONTROL' if words else 'OPEN',geometry='UNRESOLVED',matching=K,tutte_barrier=S,words=words)
            if words:d['word9']=words[0]
            (ROOT/f'survivor-{n}.json').write_text(json.dumps(d,separators=(',',':'))+'\n')
            return 'SAT',len(E)
    return 'UNKNOWN',None
if __name__=='__main__':
    for n in range(int(sys.argv[1]),int(sys.argv[2])+1):
        for s in range(n-11):
            status,m=case(n,s,float(sys.argv[3]));print(n,s,status,m,flush=True)
            if status=='SAT':break
