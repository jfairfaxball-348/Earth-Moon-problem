"""Check actual non-induced hue-transversals and exact rank-up geometry screens."""
from itertools import combinations,product
from pathlib import Path
from subprocess import run
import argparse,json
from rotation_replay import edge,verify_pages
P=Path(__file__).parent
def E(Q):return {edge(*e) for e in Q}
def K(V):return set(combinations(sorted(V),2))
def seed(H):
    G=K(range(11))-H;U=set(sum((list(e)for e in G),[]))
    assert H<=K(range(11)) and len(G)==len(U)==5
    assert all(sum(u in e for e in G)==2 for u in U)
    # Complement of a five-cycle on the rim is again a five-cycle.
def donor(s):
    P=E(s['base_pages'][0])|E(s['base_pages'][1]);V=set(range(11));seed(P)
    for d in s['steps']:
        Q=E(d['local_pages'][0])|E(d['local_pages'][1])
        a,b=d['local_gap'];q=edge(a,b);uv=edge(*d['old_edge'])
        assert uv in P and q not in Q
        if d['local_order']==9:assert Q|{q}==K(range(9))
        else:assert d['local_order']==11;seed(Q|{q})
        M=dict(d['new_map']);Z=set(M.values())
        assert set(M)==set(range(d['local_order'])) and len(M)==len(Z)
        x,=V&Z
        assert x in set(uv)&{M[a],M[b]}
        u,=set(uv)-{x};v,={M[a],M[b]}-{x}
        assert edge(u,v)==edge(*d['bridge'])
        P=(P-{uv})|{edge(M[a],M[b])for a,b in Q}|{edge(u,v)};V|=Z
        # Both deleted-edge endpoints would have to agree in any 8-word;
        # their displayed real Hajós bridge therefore prevents an 8-word.
    assert P==E(s['edges_part1'])|E(s['edges_part2']) and len(V)==29 and len(P)==134
    return P

def joined(D,H):
    n=D['n'];Q=set.union(*verify_pages(D));A,B=[list(M)for M in D['old_maps']]
    T=tuple(D['hidden_pair']);U=set(D['visible'])
    assert len(A)==len(set(A)) and len(B)==len(set(B))
    assert set(A)|set(B)==set(range(n)) and set(A)&set(B)==set(D['shared'])
    assert U==set(range(n))-set(T) and T in Q
    for a,b in (T,T[::-1]):
        assert ((a in A and b in B and a not in B and b not in A)
              or (a in B and b in A and a not in A and b not in B))
    assert Q=={T}|{edge(M[u],M[v])for M in (A,B)for u,v in H}
    w=D['word9'];p=dict(zip(sorted(U),D['visible_word8'],strict=True))
    assert len(w)==n and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in Q)
    assert all(0<=c<8 for c in p.values()) and all(p[a]!=p[b]for a,b in Q if {a,b}<=U)
    # Each single hidden deletion leaves one entire rank-nine donor. A hue
    # missing on U would have to occupy a hidden singleton (the tips are
    # adjacent), which would give that single deletion an eight-word.
    print('joined structure',n,len(Q),'visible',len(U),'hidden edge',T)

def compact(F):
    d=json.loads((P/'compact-substitute.json').read_text());n=d['n'];Z=set.union(*verify_pages(d))
    v,w=d['real_hidden_edge'];assert w==n-1 and (v,w)in Z
    U=set(range(n))-{v,w}
    assert {e for e in Z if w not in e}==F
    assert {a for a,b in Z if b==w}==set(d['neighbours'])
    g=d['word9'];p=d['visible_word8']
    assert len(g)==n and set(g)==set(range(9)) and all(g[a]!=g[b]for a,b in Z)
    assert len(p)==n-1 and all(0<=p[u]<8 for u in U) and all(p[a]!=p[b]for a,b in Z if {a,b}<=U)
    H=Z|{(u,n)for u in U};assert (n,len(Z),len(H))==(30,145,173)
    w10=g+[9];assert all(w10[a]!=w10[b]for a,b in H)
    A=[set()for _ in range(n+1)]
    for a,b in H:A[a].add(b);A[b].add(a)
    bad=[(a,b)for a,b in sorted(H)if len(A[a]&A[b])<2]
    assert bad==[(0,29),(11,21)] and all(len(A[a]&A[b])==1 for a,b in bad)
    Q=K(range(n+1))-H
    for a,b in bad:Q&=({edge(a,z)for z in A[b]-A[a]-{a}}|{edge(b,z)for z in A[a]-A[b]-{b}})
    assert not Q
    return d,Z,v

def no_eight(d,G,v,args):
    from pysat.solvers import Cadical195,Glucose4
    n=d['n'];W=set(range(n))-{v};E0={e for e in G if set(e)<=W};K=d['normalizing_clique']
    x=lambda u,c:8*u+c+1
    C=[[x(u,c)for c in range(8)]for u in sorted(W)]
    C += [[-x(a,c),-x(b,c)]for a,b in sorted(E0)for c in range(8)]
    assert set(K)<=W and set(combinations(K,2))<=E0
    C += [[x(u,c)]for c,u in enumerate(K)]
    with Cadical195(bootstrap_with=C)as s:assert s.solve() is False
    with Glucose4(bootstrap_with=C,with_proof=True)as s:
        assert s.solve()is False;D=s.get_proof()
    if D[-1].strip()!='0':D.append('0')
    args.out.mkdir(parents=True,exist_ok=True);f=args.out/'remove-old.cnf';g=args.out/'remove-old.drat'
    f.write_text(f'p cnf {8*n} {len(C)}\n'+''.join(' '.join(map(str,p))+' 0\n'for p in C));g.write_text('\n'.join(D)+'\n')
    r=run([args.drat_trim,str(f),str(g)],capture_output=True,text=True,check=True,timeout=120);assert 's VERIFIED'in r.stdout
    print('native 30/145: both single deletions still rank nine; visible 28-site induces eight; 31/173 exact ten but no two-layer split.')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--drat-trim',required=True);p.add_argument('--out',type=Path,required=True);args=p.parse_args()
    D=json.loads((P/'joined-covers.json').read_text());F=donor(D['source'])
    C=D['compact'];Q=E(C['old_body']);seed(Q);joined(C,Q)
    H=D['thin'];m=D['thin_donor_map'];Q={edge(m[u],m[v])for u,v in F}
    assert len(Q)==125 and len(set(m))==28;joined(H,Q)
    D,G,v=compact(F);no_eight(D,G,v,args)
