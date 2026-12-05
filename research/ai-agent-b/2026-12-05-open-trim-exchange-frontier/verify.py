"""Check exact chromatic capacities and labelled ancestry for both open variants."""
import gzip,itertools as it,json,math
from pathlib import Path
D=Path(__file__).resolve().parent

def clique(N,V,k):
    if k==0:return True
    while V.bit_count()>=k:
        b=V&-V;V^=b
        if clique(N,V&N[b.bit_length()-1],k-1):return True
    return False

def main():
    P=D.parent/'2026-12-05-order32-peeled-cores'/'evidence.json.gz'
    J={h['id']:h['core'] for h in json.loads(gzip.decompress(P.read_bytes()))['cores']}
    A=json.loads((D/'audit.json').read_text())
    for v in A['graphs']:
        h=json.loads((D/v['file']).read_text());n=h['n'];E={tuple(e) for e in h['edges']}
        C=h['ten_certificate'];M=h['markers'];D0=h['mark_capacities'];q=h['alpha_upper']
        assert n==32 and q==4 and n==len(C) and sorted(D0)==[2,2,3] and len(E)==len(h['edges'])
        assert all(0<=c<10 for c in C) and all(0<=u<w<n and C[u]!=C[w] for u,w in E)
        assert set(it.combinations(sorted(M),2))<=E
        N=[((1<<n)-1)^(1<<u) for u in range(n)]
        for u,w in E:N[u]^=1<<w;N[w]^=1<<u
        assert not clique(N,(1<<n)-1,5)
        assert all(not clique(N,N[u],d) for u,d in zip(M,D0)) and 9*q-sum(q-d for d in D0)==31
        G={tuple(e) for e in J[v['parent_core']]['edges']}
        dropped={tuple(e) for e in v['remove']};added={tuple(e) for e in v['add']}
        assert dropped<=G and not added&G
        assert E==G-dropped|added
        m=math.comb(n,2);d=6*n-12-len(E)
        choices=[math.comb(m,d),m*math.comb(m,d-1)-len(E)*math.comb(m-1,d-2)]
        if d==3:assert v['labelled_fill_counts']==choices
        assert len(E)==v['edges']
        print('CHECKED',v['file'],'32 vertices,',len(E),'edges, exact ten; geometry open')
    Q=json.loads((D/'inherited-fill-bans.json').read_text())
    for b in Q:
        h=json.loads((D/b['graph']).read_text());n=h['n'];E={tuple(e) for e in h['edges']}
        import hashlib
        calc=hashlib.sha256(json.dumps([n,sorted(E)],separators=(',',':')).encode()).hexdigest()
        assert calc==b['graph_sha256']
        P=b['generators'];V=list(range(n));removed=set()
        assert all(sorted(g)==V and {tuple(sorted((g[u],g[v]))) for u,v in E}==E for g in P)
        for t in b['parents']:
            A=json.loads(gzip.decompress((D/t['evidence']).read_bytes()));w=tuple(t['seed'])
            if 'source_record_index' in t:
                assert isinstance(A,list)
                H=A[t['source_record_index']]
                g=t['source_bijection'];assert sorted(g)==V and H['n']==n
                inverse={u:i for i,u in enumerate(g)}
                K={tuple(sorted((inverse[u],inverse[v]))) for u,v in H['edges']}
                assert K==E|{w}
            else:K={tuple(e) for e in A['graph']['edges']}
            assert len(K-E)==1 and K-E=={w}
            X={w}
            for step in t['transport_steps']:
                u,v=step['from'];g=P[step['generator']]
                y=tuple(sorted((g[u],g[v])))
                assert (u,v) in X and y==tuple(step['to']) and y not in X
                X.add(y)
            assert len(X)==t['image_count'] and not X&E
            removed|=X
        assert removed=={tuple(e) for e in b['blocked_edges']}
        print('CHECKED',b['graph'],len(removed),'inherited forbidden fill arcs; parents carry their own geometry certificates')
if __name__=='__main__':main()
