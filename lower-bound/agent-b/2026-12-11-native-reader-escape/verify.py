"""Replay the native partial reader triangle and its unrestricted exact closure exclusion."""
import argparse,base64,gzip,importlib,itertools as I,json,sys,tempfile
from pathlib import Path
from rotation_replay import edge as E,verify_pages
D=Path(__file__).resolve().parent
def load(p):return json.loads((D/p).read_text())
def native():
    x=load('chart.json');F=verify_pages(x);assert x['n']==20 and list(map(len,x['pages']))==[53,52]
    H=set(x['source']['source']['frame']);V=set(range(11));assert len(H)==8
    C={u for u in V if all(E(u,v)in F for v in V-{u})};R=V-C
    assert len(C)==6 and len(R)==5 and all(sum(E(v,z)in F for z in R-{v})==2 for v in R)
    (a,b),=set(I.combinations(sorted(H),2))-F
    assert all(E(a,v)in F or E(b,v)in F for v in V)
    assert all(E(a,b)in F for a,b in I.combinations((17,18,19),2))
    N=[]
    for u in (17,18,19):
        S={v for v in range(17)if E(v,u)in F};assert S<=H
        N.append({-1}|(H-S))
    assert N==[{-1,14},{-1,13,14},{-1,12,13,14,16}]
    expected={m for m in I.product(*N)if len(set(m))==3}
    assert {tuple(map(int,k.split(',')))for k in x['modes']}==expected
    for k,w in x['modes'].items():
        assert len(w)==20 and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in F)
        s,=set(range(9))-{w[u]for u in H}
        assert tuple(w[i]for i in (17,18,19))==tuple(w[int(t)]if int(t)!=-1 else s for t in k.split(','))
    # Unless third reader uses one of its two extra options, the ternary
    # pair has to cover label 13, while no adjacent pair may both copy it.
    assert all(j==13 or k==13 or k in (12,16)for i,j,k in expected)
    print('20/105 biplanar; exact',len(expected),'reader patterns, two exposed escape hues')
    return F,x['closed_word9']
def proof(F,w,tools,drat):
    sys.path.insert(0,str(Path(tools).resolve()))
    cert=importlib.import_module('earth_moon_certificate')
    Z=json.loads(gzip.decompress(base64.decodebytes((D/'partition-proof.json.gz.b64').read_bytes())))
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp)
        for f in ('graph.json','obstructions.json'):(p/f).write_text(json.dumps(Z[f]))
        (p/'nonbiplanar.drat').write_text(Z['nonbiplanar.drat'])
        n,Q,_=cert.read_graph(p/'graph.json')
        assert n==20 and set(Q)==F|{(12,19),(16,19)}
        assert len(w)==n and set(w)==set(range(9))and all(w[a]!=w[b]for a,b in Q)
        ob=[cert.validate_obstruction(n,Q,r,set(Q))for r in Z['obstructions.json']]
        nv,rows=cert.partition_formula(n,Q,ob)
        (p/'nonbiplanar.cnf').write_bytes(b''.join(cert.dimacs_lines(nv,rows)))
        res=cert.replay(p,cert.find_checker(drat),None)
        b=res['proofs']['nonbiplanar']
        assert b['status']=='VERIFIED' and b['cnf_sha256']=='a64960edd2fd48b137919e91273705072ce31f0215127c6c4336ac6345a43a4f'
        assert b['proof_sha256']=='deb5c6228de9fa73aa86aab1f746fe4997973fa04a161deb503869dd94679de1'
        print('20/107 remains nine-colourable and exact nonbiplanarity replayed',res['obstruction_counts'])
if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('--native-only',action='store_true');a.add_argument('--tools',default='tools')
    a.add_argument('--drat-trim',default='drat-trim')
    args=a.parse_args();F,w=native()
    if not args.native_only:proof(F,w,args.tools,args.drat_trim)
