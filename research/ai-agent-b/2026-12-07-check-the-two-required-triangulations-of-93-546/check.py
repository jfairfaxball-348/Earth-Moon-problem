"""Regenerate the necessary triangle-surface CNF for the pinned 93/546 target and replay its proof."""
import argparse,base64,collections as co,gzip,hashlib,itertools as it,json,subprocess,tempfile
from pathlib import Path
from pysat.card import CardEnc,EncType
from pysat.formula import CNF,IDPool
P=Path(__file__).resolve().parent
def e(a,b):return tuple(sorted((a,b)))
def target():
    src=P.parent/'2026-12-07-let-two-actual-probes-see-the-whole-right-bank'/'native-batched-conflicts.json.gz.b64'
    z=json.loads(gzip.decompress(base64.b64decode(src.read_text())))
    q=next(v for v in z['targets']if v['n']==93)
    h=q['right_n'];n=q['n'];E=set(map(tuple,q['frame']))
    for i,(k,pp,rr,_,_) in enumerate(q['modules']):
        b=h+4+10*i;v=[*range(b,b+10),*pp,*rr]
        F=set(map(tuple,z['templates'][k]['edges']))-{(10,11)}
        E|={e(v[x],v[y])for x,y in F}
    assert len(E)==q['edge_count']==546==6*n-12
    return n,E
def formula(n,E):
    V=range(n);N=[set()for _ in V]
    for u,v in E:N[u].add(v);N[v].add(u)
    triangles=sorted((u,v,w)for u,v in E for w in N[u]&N[v]if v<w)
    assert len(triangles)==1231
    I=IDPool();X={f:I.id((0,f))for f in sorted(E)}
    S=[{t:I.id((1+j,t))for t in triangles}for j in (0,1)]
    incident=co.defaultdict(list);Z=[]
    for t in triangles:
        for f in it.combinations(t,2):incident[f].append(t)
    for j in (0,1):
        k=1-2*j
        for f,T in incident.items():
            a=k*X[f];b=[S[j][t]for t in T]
            Z.extend([-v,a]for v in b)
            if len(b)>2:Z+=CardEnc.atmost(b,2,vpool=I,encoding=EncType.seqcounter).clauses
            Z+=[c+[-a]for c in CardEnc.atleast(b,2,vpool=I,encoding=EncType.seqcounter).clauses]
        for u in V:
            Z+=CardEnc.atleast([k*X[e(u,v)]for v in sorted(N[u])],3,vpool=I,encoding=EncType.seqcounter).clauses
    Z+=CardEnc.equals(list(X.values()),3*n-6,vpool=I,encoding=EncType.cardnetwrk).clauses
    Z.append([X[min(E)]])
    assert len(Z)==191303
    return CNF(from_clauses=Z)
def main():
    p=argparse.ArgumentParser();p.add_argument('--checker',default='drat-trim');a=p.parse_args()
    n,E=target();f=formula(n,E)
    with tempfile.TemporaryDirectory()as d:
        D=Path(d);cnf=D/'target.cnf';proof=D/'target.drat'
        f.to_file(str(cnf))
        assert hashlib.sha256(cnf.read_bytes()).hexdigest()=="1d63761b9761a1fe249e4325035a8d20f0515fdab758b895fa3887a3db36058e"
        raw=base64.b64decode((P/'triangle-proof.drat.gz.b64').read_text())
        assert hashlib.sha256(raw).hexdigest()=="c236f4bf5e272abf8f1a7276bc8cc88bd171fb0860c225400dc0e89c39f8526d"
        proof.write_bytes(gzip.decompress(raw))
        z=subprocess.run([a.checker,str(cnf),str(proof)],capture_output=True,text=True,timeout=60)
        assert z.returncode==0 and 's VERIFIED' in z.stdout
    print('Independently verified: exact 93/546 cannot have two planar layers')
if __name__=='__main__':main()
