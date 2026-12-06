"""Reconstruct the ordinary CNF of a certified fixed-page hub scope."""
import argparse,collections,gzip,hashlib,itertools as it,json,subprocess,tempfile
from pathlib import Path

import networkx as nx
from pysat.card import CardEnc,EncType
from pysat.solvers import Solver

def graph(n,E):
    G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(E);return G

def independent_menu(n,m,P,J,old=False):
    W=list(it.product(range(n),range(n,m)))+list(J)
    if old:W+=list(set(it.combinations(range(n),2))-(P[0]|P[1]))
    result=[]
    for e in sorted(W):
        for j in (0,1):
            if nx.check_planarity(graph(m,P[j]|{e}))[0]:result.append((j,e))
    return result

def reconstruct(h,verify=True):
    n=h['n'];k=h['new'];m=n+k;J=set(map(tuple,h['template']))
    assert 0<=k<=4 and J<=set(it.combinations(range(n,m),2))
    P=[set(map(tuple,W)) for W in h['base']];U=P[0]|P[1]
    assert not P[0]&P[1] and h['minimum_new_degree']==9
    assert all(0<=u<v<n for u,v in U)
    entries=[(j,tuple(e)) for j,e in h['optional']]
    if verify:
        assert all(nx.check_planarity(graph(m,W))[0] for W in P)
        assert entries==independent_menu(n,m,P,J,h.get("allow_old_chords",False))
    X={e:i+1 for i,e in enumerate(entries)};A=collections.defaultdict(list)
    for j,e in entries:A[e].append(X[j,e])
    assert len(X)==len(entries)
    hard=[]
    for e,D in sorted(A.items()):
        if len(D)>1:hard.extend([-x,-y] for x,y in it.combinations(D,2))
        if e in J:hard.append(D)
    if not J<=set(A):hard.append([])
    top=len(X)
    for v in range(n,m):
        ids=sorted(i for (j,e),i in X.items() if v in e)
        if len(ids)<9:hard.append([]);continue
        cs=CardEnc.atleast(lits=ids,bound=9,top_id=top,encoding=EncType.seqcounter)
        hard.extend(cs.clauses);top=max(top,cs.nv)
    for j in (0,1):
        ids=sorted(i for (q,_),i in X.items() if q==j)
        cap=3*m-6-len(P[j])
        if cap<len(ids):
            cs=CardEnc.atmost(lits=ids,bound=cap,top_id=top,encoding=EncType.seqcounter)
            hard.extend(cs.clauses);top=max(top,cs.nv)

    geometry=[]
    for z in h['geometry']:
        j=z['page']
        if 'optional_pair' in z:
            F=set(map(tuple,z['optional_pair']));assert len(F)==2 and not F&U
            G=P[j]|F
        elif 'optional_star' in z:
            F=set(map(tuple,z['optional_star']));assert len(F)==3 and not F&U
            G=P[j]|F
        elif 'optional_bundle' in z:
            F=set(map(tuple,z['optional_bundle']));assert F and not F&U
            G=P[j]|F
        else:
            G=set(map(tuple,z['literal_edges']));F=G-P[j];assert F
        if verify:assert not nx.check_planarity(graph(m,G))[0]
        geometry.append([-X[j,e] for e in sorted(F)])
    assignments=[C for C in it.product(range(9),repeat=k) if all(C[u-n]!=C[v-n] for u,v in J)]
    palettes=[]
    for c in h['colourings']:
        assert len(c)==n and all(0<=u<9 for u in c) and all(c[u]!=c[v] for u,v in U)
        Q=collections.defaultdict(list)
        D0=[]
        for (j,(u,v)),l in X.items():
            if u<n<=v:Q[v,c[u]].append(l)
            elif v<n and c[u]==c[v]:D0.append(l)
        # Keep all palette clauses, including redundant ones. The proof
        # reconstructed here need not match the search's clause ordering.
        C=[sorted(D0+[l for v,c0 in zip(range(n,m),D) for l in Q[v,c0]]) for D in assignments]
        palettes.append(C)
    return top,hard,geometry,palettes

def replay(h,formula=None):
    assert h['state']=='complete'
    top,B,G,C=reconstruct(h,True)
    clauses=B+G+list(it.chain.from_iterable(C))
    if formula:
        with open(formula,'w') as f:
            f.write(f'p cnf {top} {len(clauses)}\n')
            for a in clauses:f.write(' '.join(map(str,a))+' 0\n')
    if [] not in clauses:
        with Solver(name='cadical195',bootstrap_with=clauses) as S:
            assert not S.solve()
    return len(G),len(C),len(clauses)


def mask(n,k,J):
    E={tuple(sorted((u-n,v-n))) for u,v in J}
    K=list(it.combinations(range(k),2))
    return min(sum(1<<i for i,(u,v) in enumerate(K) if tuple(sorted((T[u],T[v]))) in E)
               for T in it.permutations(range(k)))

def main():
    v=argparse.ArgumentParser();v.add_argument('--checker');a=v.parse_args()
    P=Path(__file__).resolve().parent;H=[]
    for q in sorted(P.glob('certificate-*.json.gz')):
        H.extend(json.loads(gzip.decompress(q.read_bytes())))
    summary=json.loads((P/'summary.json').read_text());assert len(H)==summary['templates']
    roots={}
    with tempfile.TemporaryDirectory() as d:
        D=Path(d);F=D/'placement.cnf';G=D/'placement.drat'
        for r in H:
            h=r['scope'];k=h['new'];n=h['n'];name=r['root']
            mode=bool(h.get('allow_old_chords',False))
            attrs=(n,h['base'],mode)
            a0,s=roots.setdefault(name,(attrs,set()));assert a0==attrs
            tag=(k,mask(n,k,h['template']));assert tag not in s;s.add(tag)
            z=replay(h,F)
            if a.checker:
                if r['proof'] is None:
                    from pysat.formula import CNF
                    with Solver(name='g4',with_proof=True,
                                bootstrap_with=CNF(from_file=str(F)).clauses) as T:
                        assert not T.solve()
                        W=T.get_proof() or []
                    if not W or W[-1].strip()!='0':W.append('0')
                    G.write_text('\n'.join(W)+'\n')
                else:
                    G.write_text(r['proof'])
                    assert hashlib.sha256(G.read_bytes()).hexdigest()==r['original_external_trace_sha256']
                w=subprocess.run([a.checker,str(F),str(G)],capture_output=True,text=True,timeout=135)
                assert 's VERIFIED' in w.stdout
            print(name,tag,z,'external proof verified' if a.checker else '',flush=True)
    assert set(roots)==set(summary['roots'])
    for name,((n,b,mode),U) in roots.items():
        if mode:
            assert U=={(0,0),(1,0),(2,0),(2,1)}
        else:
            E=list(it.combinations(range(4),2))
            possible={mask(0,4,[e for i,e in enumerate(E) if (j>>i)&1]) for j in range(1<<6)}
            assert len(possible)==11 and U=={(4,z) for z in possible}
        assert summary['roots'][name]==dict(n=n,template_count=len(U),edges_by_page=list(map(len,b)))
    print('Complete and independently checked:',len(H),'templates on',len(roots),'labelled scopes.')
if __name__=='__main__':main()
