"""Adaptive reference proof or search for a fixed split plus one new edge."""
import argparse,collections,gzip,itertools,json,subprocess,threading,time
from pathlib import Path

def read(p):return json.loads(gzip.decompress(Path(p).read_bytes()))
def bits(m):
    while m:
        b=m&-m;m-=b;yield b.bit_length()-1
def edge(u,v):return tuple(sorted((u,v)))
def norm(c):
    z={};return tuple(z.setdefault(k,len(z)) for k in c)
def forbid_triples(n,E,S):
    A=[0]*n
    for u,v in E:A[u]|=1<<v;A[v]|=1<<u
    F={(u,v,w) for m in S for u,v,w in itertools.combinations(bits(m),3)}
    V=[]
    allmask=(1<<n)-1
    for T in sorted(F):
        h=sum(1<<i for i in T);left=allmask^h
        while left:
            Z=left&-left;left^=Z;adj=0
            while Z:
                z=Z&-Z;Z^=z
                N=A[z.bit_length()-1];adj|=N&h;y=N&left
                Z|=y;left^=y
            if adj==h:V.append(T);break
    return V
class Model:
    def __init__(self,n,P,S,xy):
        from pysat.card import CardEnc,EncType
        self.n=n;self.P=P;self.S=S;self.xy=xy;N=n+2
        self.H=[P[j]|({(n,n+1)} if xy==j else set()) for j in range(2)]
        self.A=[{},{}];self.W={};self.top=0;self.F=[]
        F=self.F;v=self.v;A=self.A;W=self.W
        def atmost(xs,k):
            if k<0:F.append([]);return
            if len(xs)<=k:return
            d=CardEnc.atmost(xs,bound=k,top_id=self.top,encoding=EncType.seqcounter)
            self.top=max(self.top,d.nv);F.extend(d.clauses)
        for x in (n,n+1):
            for u in range(n):
                e=(u,x);a,b,w=v(),v(),v();A[0][e]=a;A[1][e]=b;W[e]=w
                F.extend([[-a,-b],[-a,w],[-b,w],[-w,a,b]])
            atmost([-W[u,x] for u in range(n)],n-8)
        self.triples=[]
        for j in range(2):
            atmost(list(A[j].values()),3*N-6-len(self.H[j]))
            for G in ([(n,n+1)] if j==xy else [(n,),(n+1,)]):
                L=[]
                for m in S[j]:
                    p=v();L.append(p)
                    F.extend([-p,-A[j][u,x]] for x in G for u in range(n) if not m>>u&1)
                F.append(L)
            T=forbid_triples(n,P[j],S[j]);self.triples.append(len(T))
            F.extend([-A[j][u,x] for u in q for x in (n,n+1)] for q in T)
        # Non-strict lexicographic order of the two old-contact words.
        t=v();F.append([t])
        for u in range(n):
            a,b=W[u,n],W[u,n+1];h=v()
            F.extend([[-t,-a,b],[-h,t],[-h,-a,b],[-h,a,-b],[-t,-a,-b,h],[-t,a,b,h]])
            t=h
    def v(self):
        self.top+=1;return self.top
    def add_palette(self,c):
        n=self.n;v=self.v;F=self.F
        assert len(c)==n and set(c)<=set(range(9)) and all(c[u]!=c[v] for E in self.P for u,v in E)
        L={}
        for x in (n,n+1):
            for k in range(9):
                p=v();L[x,k]=p
                V=[self.W[u,x] for u in range(n) if c[u]==k]
                F.append([-p,*V]);F.extend([-q,p] for q in V)
        # Hall failure: an empty list, or both lists contained in one
        # common singleton. One guard variable selects a certificate.
        G=[]
        for x in (n,n+1):
            z=v();G.append(z);F.extend([-z,L[x,k]] for k in range(9))
        for a in range(9):
            z=v();G.append(z)
            F.extend([-z,L[x,k]] for x in (n,n+1) for k in range(9) if k!=a)
        F.append(G)
    def cut(self,j,X,validate=False):
        X={tuple(e) for e in X}
        assert j in (0,1) and X<=self.H[j]|self.A[j].keys()
        if validate:
            import networkx as nx
            H=nx.Graph();H.add_nodes_from(range(self.n+2));H.add_edges_from(sorted(X))
            assert not nx.check_planarity(H)[0]
        self.F.append(sorted(-self.A[j][e] for e in X if e in self.A[j]))
    def graph(self,positive):
        return [H|{e for e,x in D.items() if x in positive} for H,D in zip(self.H,self.A)]

def base(z,i):
    r=next(a for a in z['rows'] if a['id']==i);L=[z['support_pages'][k] for k in r['pages']]
    G=[set(map(tuple,q['edges'])) for q in L];A=[q['support_masks'] for q in L]
    n=z['root']['n'];old={tuple(e) for j in (1,2) for e in z['root'][f'edges_part{j}']}
    assert n==38 and G[0]|G[1]==old and not G[0]&G[1]
    return n,G,A
def proof(F,target,checker,seconds=None):
    from pysat.solvers import Solver
    from pysat.formula import CNF
    z=CNF(from_clauses=F);f=target/'replay.cnf';p=target/'replay.drat';z.to_file(str(f))
    with Solver(name='g4',bootstrap_with=F,with_proof=True) as s:
        if seconds is None:b=s.solve()
        else:
            t=threading.Timer(max(.02,seconds),s.interrupt);t.daemon=True;t.start()
            try:b=s.solve_limited(expect_interrupt=True)
            finally:t.cancel()
        if b is None:
            f.unlink();return None
        assert b is False
        P=s.get_proof() or []
        if not P or P[-1].strip()!='0':P.append('0')
    p.write_text('\n'.join(P)+'\n')
    r=subprocess.run([checker,str(f),str(p)],text=True,capture_output=True,check=True)
    assert 's VERIFIED' in r.stdout,r.stdout[-600:]
    import hashlib
    info=dict(clauses=len(F),proof_sha256=hashlib.sha256(p.read_bytes()).hexdigest())
    f.unlink();p.unlink();return info
def verify(z,folder,checker):
    q=json.loads((folder/'certificate.json').read_text());n,P,S=base(z,q['split'])
    m=Model(n,P,S,q['xy_page'])
    for p in q['palettes']:m.add_palette(p)
    for j,W in q['cuts']:m.cut(j,W,True)
    k=proof(m.F,folder,checker)
    print(folder.name,'independently verified',k,'static triples',m.triples,flush=True)
def run(z,i,xy,seeds,folder,T,checker):
    from fast_planarity import check as fast
    from graph_9_colour_replay import solve
    from pysat.solvers import Solver
    from search_varied import dump
    n,P,S=base(z,i);m=Model(n,P,S,xy);E=P[0]|P[1];V=set();C=[];G=set();st=collections.Counter()
    st['static-shared-triples']=sum(m.triples)
    def status(x):dump(str(folder/'status.json'),dict(state=x,split=i,xy_page=xy,counts=dict(st)))
    def palette(c):
        k=norm(c)
        if k in V:return False
        V.add(k);m.add_palette(k);st['known-palettes']=len(V);return True
    for p in seeds:palette(p)
    assert V
    f=0
    with Solver(name='cadical195',bootstrap_with=m.F) as s:
        while time.monotonic()<T-.3:
            if time.monotonic()>f:f=time.monotonic()+8;status('working')
            s.conf_budget(18000);r=s.solve_limited()
            if r is None:st['cadical-caps']+=1;continue
            if r is False:break
            st['master-models']+=1
            Q=m.graph(set(s.get_model()));assert not Q[0]&Q[1]
            bad=False
            for j,H in enumerate(Q):
                a,W=fast(range(n+2),sorted(H),witness=True)
                if a:continue
                W=sorted({edge(*e) for e in W})
                assert set(W)<=H
                k=len(m.F);m.cut(j,W)
                p=tuple(m.F[-1]);assert p not in G;G.add(p)
                s.add_clause(m.F[k]);C.append((j,W));bad=True
                st['geometry-cuts']+=1
            if bad:continue
            st['actual-planar']+=1
            F=Q[0]|Q[1];r,c,*_=solve(n+2,F,9,min(4,max(.05,T-time.monotonic()-.18)));st['nine-'+r]+=1
            k=dict(n=n+2,edges_part1=sorted(Q[0]),edges_part2=sorted(Q[1]),old_split=i)
            if r=='SAT':
                pos=len(m.F);assert palette(c[:n]);s.append_formula(m.F[pos:])
                dump(str(folder/f"proper9-{st['nine-SAT']:04}.json"),dict(k,colouring9=c))
                continue
            if r=='UNKNOWN':dump(str(folder/'unknown.json'),k);status('unknown');return 'unknown'
            r,c,*_=solve(n+2,F,10,min(8,max(.06,T-time.monotonic()-.15)))
            if r=='SAT':dump(str(folder/'planar-non9-reserve.json'),dict(k,colouring10=c))
            else:dump(str(folder/'planar-non9-needs-upper.json'),k)
            status('reserve');return 'reserve'
        else:status('budget');return 'budget'
    dirs=dict(split=i,xy_page=xy,palettes=sorted(V),cuts=C)
    (folder/'certificate.json').write_text(json.dumps(dirs,separators=(',',':'))+'\n')
    # Rebuild the exact proposition independently from the stored cuts.
    A=Model(n,P,S,xy)
    for p in dirs['palettes']:A.add_palette(p)
    for j,W in C:A.cut(j,W,True)
    info=proof(A.F,folder,checker,max(.15,T-time.monotonic()-.1))
    if info is None:status('native-only');return 'native-only'
    dump(str(folder/'external.json'),info);status('verified');return 'verified'
def main():
    p=argparse.ArgumentParser();p.add_argument('atlas');p.add_argument('palettes');p.add_argument('checker')
    p.add_argument('--out',type=Path,required=True);p.add_argument('--seconds',type=float,default=190)
    p.add_argument('--each',type=float,default=19);p.add_argument('--ids',type=int,nargs='+',default=list(range(1,10)))
    p.add_argument('--verify',action='store_true');p.add_argument('--single-seed',action='store_true');a=p.parse_args()
    z=read(a.atlas);J=json.loads(Path(a.palettes).read_text());Q={i:J['palettes'][k] for i,k in J['rows']}
    if a.verify:
        seen=set()
        for d in sorted(a.out.iterdir()):
            if not (d/'certificate.json').exists():continue
            q=json.loads((d/'certificate.json').read_text());key=q['split'],q['xy_page']
            assert key not in seen;seen.add(key)
            verify(z,d,a.checker)
        assert seen==set(itertools.product(range(1,11),(0,1)))
        return
    T=time.monotonic()+a.seconds;a.out.mkdir(parents=True,exist_ok=True);D=[]
    for i,j in itertools.product(a.ids,range(2)):
        if time.monotonic()>T-.7:break
        d=a.out/f'split-{i:03}-xy-{j}';d.mkdir()
        M=[Q[i]] if i in Q else []
        if not a.single_seed or not M:M.extend(z['palette_basis'][:4])
        r=run(z,i,j,M,d,min(T-.12,time.monotonic()+a.each),a.checker)
        D.append((i,j,r));(a.out/'summary.json').write_text(json.dumps(D,separators=(',',':'))+'\n')
        print(i,j,r,flush=True)
        if r=='reserve':return
if __name__=='__main__':main()
