"""Compile/replay the fixed-palette obstruction search for one odd cycle."""
import argparse,gzip,itertools,json,subprocess,threading,time
from pathlib import Path
import networkx as nx
from pysat.card import CardEnc,EncType
from pysat.solvers import Solver

def edge(u,v):return (u,v) if u<v else (v,u)
def read(p):return json.loads(gzip.decompress(Path(p).read_bytes()))
def pos(m):
    while m:
        q=m&-m;m-=q
        yield q.bit_length()-1
def domain(z,c,scope,word):
    n=z['root']['n'];r=len(word);N=n+r
    assert n==38 and r>=3 and r%2==1 and set(word)<={0,1}
    q=z['rotations'][scope];assert q['id']==scope
    P=[set(map(tuple,z['root'][f'edges_part{j}'])) for j in (1,2)];U=P[0]|P[1]
    assert not P[0]&P[1] and len(U)==193 and len(c)==n and all(0<=p<=8 for p in c)
    assert all(c[u]!=c[v] for u,v in U)
    for j,a in q['moves']:
        e=tuple(a);P[j].remove(e);P[1-j].add(e)
    H=[{edge(i,(i+1)%r) for i,b in enumerate(word) if b==j} for j in (0,1)]
    B=[P[j]|{(n+u,n+v) for u,v in H[j]} for j in (0,1)]
    F=[];top=0;A=[{},{}];W={};Q={}
    def v():
        nonlocal top
        top+=1;return top
    def atmost(L,k):
        nonlocal top
        if k<0:F.append([]);return
        if len(L)<=k:return
        a=CardEnc.atmost(L,bound=k,top_id=top,encoding=EncType.seqcounter)
        top=max(top,a.nv);F.extend(a.clauses)
    for i in range(n,N):
        for u in range(n):
            e=(u,i);x,y,b=v(),v(),v()
            A[0][e]=x;A[1][e]=y;W[e]=b
            F.extend([[-x,-y],[-x,b],[-y,b],[-b,x,y]])
        atmost([-W[u,i] for u in range(n)],n-7)
    faces=[list(dict.fromkeys(sum(1<<u for u in set(L)) for L in X)) for X in q['faces']]
    colour=lambda m:sum(1<<j for j in {c[u] for u in pos(m)})
    assert all(colour(x|y).bit_count()<=7 for x,y in itertools.product(*faces))
    for j in range(2):
        atmost(list(A[j].values()),3*N-6-len(B[j]))
        G=nx.Graph();G.add_nodes_from(range(r));G.add_edges_from(sorted(H[j]))
        for X in sorted(tuple(sorted(X)) for X in nx.connected_components(G)):
            F0=[]
            for y in faces[j]:
                p=v();F0.append(p)
                F.extend([-p,-A[j][u,i+n]] for i in X for u in range(n) if not y>>u&1)
            F.append(F0)
    for i in range(n,N):
        for j in range(9):
            f=v();Q[i,j]=f
            L=[W[u,i] for u in range(n) if c[u]==j]
            F.append([f,*L]);F.extend([-f,-x] for x in L)
    G=[]
    for a,b in itertools.combinations(range(9),2):
        p=v();G.append(p)
        F.extend([-p,Q[i,j] if j in (a,b) else -Q[i,j]] for i in range(n,N) for j in range(9))
    F.append(G)
    return n,N,F,A,B,W

def add_palette(n,N,F,W,c,old):
    assert len(c)==n and set(c)<=set(range(9)) and all(c[u]!=c[v] for u,v in old)
    top=max(abs(x) for q in F for x in q)
    def fresh():
        nonlocal top
        top+=1;return top
    L={}
    for i in range(n,N):
        for j in range(9):
            t=fresh();L[i,j]=t
            Q=[W[u,i] for u in range(n) if c[u]==j]
            F.append([t,*Q]);F.extend([-t,-q] for q in Q)
    # Deterministic reachability from every first-vertex colour.
    for first in range(9):
        prev=[L[n,first] if a==first else None for a in range(9)]
        for i in range(n+1,N):
            now=[]
            for a in range(9):
                q=fresh();now.append(q)
                C=[u for j,u in enumerate(prev) if j!=a and u is not None]
                F.append([-q,L[i,a]]);F.append([-q,*C])
                F.extend([-u,-L[i,a],q] for u in C)
            prev=now
        F.extend([-q] for j,q in enumerate(prev) if j!=first)

def recompile(atlas,c,scope,word,P,C,replay):
    n,N,F,A,B,W=domain(atlas,c,scope,word)
    old={e for H in B for e in H if e[1]<n}
    for p in P:add_palette(n,N,F,W,p,old)
    for j,K in C:F.append(cut_clause(N,A,B,j,set(map(tuple,K)),replay))
    return n,N,F,A,B,W

def cut_clause(N,A,B,j,K,replay):
    assert j in (0,1) and K<=B[j]|set(A[j])
    if replay:
        G=nx.Graph();G.add_nodes_from(range(N));G.add_edges_from(sorted(K))
        assert not nx.check_planarity(G)[0]
    return sorted(-A[j][e] for e in K if e in A[j])

def save_formula(F,p):
    with p.open('w') as fh:
        fh.write(f'p cnf {max(abs(x) for q in F for x in q)} {len(F)}\n')
        for D in F:fh.write(' '.join(map(str,D))+' 0\n' if D else '0\n')

def verify(atlas,c,d,checker):
    q=json.loads((d/'certificate.json').read_text())
    n,N,F,A,B,W=recompile(atlas,c,q['host'],q['word'],q.get('extra_palettes',[]),q['cuts'],True)
    temp=d/'replay.cnf';save_formula(F,temp)
    p=d/'replay.drat'
    archive=d/'proof.drat.gz'
    if archive.exists():
        p.write_bytes(gzip.decompress(archive.read_bytes()))
    else:
        # Recompile the exact checked formula and generate a fresh trace.
        # External checking, not the solver return code, is the verdict.
        with Solver(name='g4',bootstrap_with=F,with_proof=True) as s:
            assert s.solve() is False
            proof=s.get_proof() or []
            if not proof or proof[-1].strip()!='0':proof.append('0')
        p.write_text('\n'.join(proof)+'\n')
    rr=subprocess.run([checker,str(temp),str(p)],text=True,capture_output=True)
    assert rr.returncode==0 and 's VERIFIED' in rr.stdout,rr.stdout[-800:]
    temp.unlink();p.unlink()
    print(d.name,'verified clauses',len(F),'geometry cuts',len(q['cuts']),flush=True)

def native(atlas,c,d,scope,word,T,checker,adapt=False):
    from fast_planarity import check
    n,N,F,A,B,W=domain(atlas,c,scope,word)
    if any(not q for q in F):return 'static'
    C=[];seen=set();P=[]
    Old={e for H in B for e in H if e[1]<n}
    with Solver(name='cadical195',bootstrap_with=F) as s:
        while time.monotonic()<T-1.5:
            s.conf_budget(16000);a=s.solve_limited()
            if a is None:continue
            if a is False:break
            S=set(s.get_model());bad=0
            for j in range(2):
                H=B[j]|{e for e,x in A[j].items() if x in S}
                b,K=check(range(N),sorted(H),witness=True)
                if b:continue
                K={edge(*e) for e in K};X=cut_clause(N,A,B,j,K,False)
                assert K<=H and (j,tuple(X)) not in seen
                seen.add((j,tuple(X)));s.add_clause(X);F.append(X);C.append((j,sorted(K)));bad+=1
            if not bad:
                H=[B[j]|{e for e,x in A[j].items() if x in S} for j in (0,1)]
                assert not H[0]&H[1]
                q=dict(n=N,host=scope,word=word,edges_part1=sorted(H[0]),edges_part2=sorted(H[1]))
                if not adapt:
                    (d/'actual-blocker.json').write_text(json.dumps(q));return 'actual-blocker'
                from graph_9_colour_replay import solve
                st,p,*_=solve(N,H[0]|H[1],9,min(3.5,max(.05,T-time.monotonic()-.35)))
                if st=='UNKNOWN':
                    (d/'unknown.json').write_text(json.dumps(q));return 'unknown'
                if st=='UNSAT':
                    st,p,*_=solve(N,H[0]|H[1],10,min(6,max(.06,T-time.monotonic()-.2)))
                    if st=='SAT':
                        q['colouring10']=p;name='planar-non9-reserve.json'
                    else:name='planar-non9-needs-upper.json'
                    (d/name).write_text(json.dumps(q));return 'reserve'
                q['colouring9']=p
                (d/f"proper9-{len(P):04}.json").write_text(json.dumps(q,separators=(',',':'))+'\n')
                p=p[:n];assert p not in P;P.append(p)
                base=len(F);add_palette(n,N,F,W,p,Old);s.append_formula(F[base:])
        else:return 'budget'
    if time.monotonic()>T-1.2:return 'budget'
    n,N,F,A,B,W=recompile(atlas,c,scope,word,P,C,False)
    with Solver(name='g4',bootstrap_with=F,with_proof=True) as s:
        t=threading.Timer(max(.1,T-time.monotonic()-.7),s.interrupt);t.daemon=True;t.start()
        try:a=s.solve_limited(expect_interrupt=True)
        finally:t.cancel()
        if a is None:return 'proof-budget'
        assert a is False
        proof=s.get_proof() or []
        if not proof or proof[-1].strip()!='0':proof.append('0')
    (d/'proof.drat.gz').write_bytes(gzip.compress(('\n'.join(proof)+'\n').encode(),mtime=0))
    (d/'certificate.json').write_text(json.dumps(dict(host=scope,word=word,cuts=C,extra_palettes=P),separators=(',',':'))+'\n')
    verify(atlas,c,d,checker);return 'verified'
def representatives(r):
    done=set()
    for i in range(1<<r):
        x=tuple(i>>j&1 for j in range(r))
        if x in done:continue
        for w in (x,x[::-1]):
            for j in range(r):done.add(w[j:]+w[:j])
        yield x
def main():
    p=argparse.ArgumentParser();p.add_argument('atlas');p.add_argument('palette');p.add_argument('checker')
    p.add_argument('--out',type=Path,required=True);p.add_argument('--verify',action='store_true');p.add_argument('--complete-five',action='store_true');p.add_argument('--complete-seven',action='store_true');p.add_argument('--complete-all-assignments',type=int)
    p.add_argument('--seconds',type=float,default=110);p.add_argument('--each',type=float,default=24);p.add_argument('--cycle-length',type=int,choices=[3,5,7,9,11],default=5);p.add_argument('--adaptive',action='store_true');p.add_argument('--host',type=int,default=0);p.add_argument('--pattern',type=str,nargs='*',default=[])
    a=p.parse_args();Z=read(a.atlas);c=json.loads(Path(a.palette).read_text())['entries'][0]['palette'];T=time.monotonic()+a.seconds
    if a.verify:
        W=set()
        for d in sorted(a.out.iterdir()):
            if not (d/'certificate.json').exists():continue
            q=json.loads((d/'certificate.json').read_text())
            verify(Z,c,d,a.checker)
            assert (q['host'],tuple(q['word'])) not in W
            W.add((q['host'],tuple(q['word'])))
        if a.complete_five:assert W=={(0,word) for word in representatives(5)}
        if a.complete_seven:assert W=={(0,word) for word in representatives(7)}
        if a.complete_all_assignments is not None:assert W=={(0,word) for word in representatives(a.complete_all_assignments)}
        assert W
        return
    for word in representatives(a.cycle_length):
        if a.pattern and ''.join(map(str,word)) not in a.pattern:continue
        if time.monotonic()>T-.9:break
        d=a.out/''.join(map(str,word));d.mkdir(parents=True,exist_ok=True)
        b=native(Z,c,d,a.host,word,min(T-.1,time.monotonic()+a.each),a.checker,a.adaptive)
        print(d.name,b,flush=True)
        if b=='reserve':return
if __name__=='__main__':main()
