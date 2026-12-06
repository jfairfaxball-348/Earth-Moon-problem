"""Exploit a disconnected donor page as a second, independent contact socket."""
import argparse,collections,itertools,json,random,time
from pathlib import Path
import networkx as nx
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'2026-12-06-constructive-multiport-grafts'))
from tunnel import edge,adj,nine_core_size,solve
from graft import whole_faces

def choose_face(F,r,power=.35):
    return r.choices(F,weights=[len(U)**power for U in F],k=1)[0]

def cyclic_annulus(A,B,r):
    """Staircase triangulation of an annulus with given disjoint boundaries."""
    a,b=len(A),len(B)
    for _ in range(20):
        D=[1]*a+[0]*b;r.shuffle(D)
        i=r.randrange(a);j=r.randrange(b);u=i;v=j;R=set()
        for z in D:
            R.add(edge(A[i],B[j]))
            if z:i=(i+1)%a
            else:j=(j+1)%b
        if len(R)==a+b and (i,j)==(u,v):return R
    return None

def source(path):
    z=json.loads(Path(path).read_text());n=z['n'];E=[{tuple(e) for e in z[f'edges_part{j}']} for j in (1,2)]
    F=[]
    for G in E:
        C=whole_faces(n,G)
        F.append([U for U in C if len(U)>=3 and len(set(U))==len(U)])
    return n,E,F

def main():
    p=argparse.ArgumentParser();p.add_argument('bank');p.add_argument('hosts',nargs='+');p.add_argument('--out',required=True,type=Path)
    p.add_argument('--seconds',type=int,default=118);p.add_argument('--seed',type=int,default=182953)
    a=p.parse_args();r=random.Random(a.seed);D=a.out;D.mkdir(exist_ok=True,parents=True);T0=time.monotonic()+a.seconds
    b=json.loads(Path(a.bank).read_text());m,donor,F=source(a.bank);iso=b['isolated'];assert m==11 and iso==5
    assert all(iso not in e for e in donor[0]);assert all(edge(iso,v) in donor[1] for v in range(m) if v!=iso)
    assert all(F)
    hosts=[source(p) for p in a.hosts];K=collections.Counter();O=collections.Counter();best=None;seen=set()
    def save(st):
        (D/'status.json').write_text(json.dumps(dict(state=st,stats=dict(K),orders=dict(O),best=best)))
    while time.monotonic()<T0-.55:
        i=r.randrange(len(hosts));n,H,W=hosts[i]
        # Distinct old faces on the first page hold disjoint interior
        # components; the isolated bank gets its own star socket.
        A,C=choose_face(W[0],r),choose_face(W[0],r)
        if set(A)==set(C):continue
        B=choose_face(W[1],r);X=choose_face(F[0],r);Y=choose_face(F[1],r)
        if n==11 and not set(range(5))<=set(A)|set(B)|set(C) and r.random()<.93:continue
        X=tuple(n+v for v in (X if r.random()<.5 else X[::-1]))
        Y=tuple(n+v for v in (Y if r.random()<.5 else Y[::-1]))
        M=cyclic_annulus(A,X,r);N=cyclic_annulus(B,Y,r)
        if M is None or N is None:continue
        M|={(u,n+iso) for u in C}
        if M&N:K['cross-overlap']+=1;continue
        L=[H[0]|{(u+n,v+n) for u,v in donor[0]}|M,H[1]|{(u+n,v+n) for u,v in donor[1]}|N]
        E=L[0]|L[1]
        if len(E)>6*(m+n)-12:raise AssertionError('annular capacity failure')
        Z=(n,frozenset(E))
        if Z in seen:K['known']+=1;continue
        seen.add(Z);K['new-assemblies']+=1;O[n+m]+=1
        if len(seen)>=60000:seen.clear()
        allfive=(n==11 and set(range(5))<={u for u,v in M|N})
        if allfive:K['all-five-rim-contacts']+=1
        q=nine_core_size(adj(n+m,E))
        if q<21:K['core-too-small']+=1;continue
        c=min(.6,max(.06,T0-time.monotonic()-.4))
        s,w=solve(n+m,E,9,c);K['nine-'+s]+=1
        score=(q,len(E)-6*(n+m)+12,len(M|N))
        def record(k,col):
            assert not(L[0]&L[1])
            assert all(nx.check_planarity(nx.Graph(sorted(V)))[0] for V in L)
            if col:assert all(col[u]!=col[v] for u,v in E)
            return dict(n=n+m,edges_part1=sorted(L[0]),edges_part2=sorted(L[1]),nine_core=q,host=a.hosts[i],
                        socket_annulus_page1=A,socket_bank_page1=C,socket_annulus_page2=B,guest_bank=n+iso,**{k:col})
        if s=='UNSAT':
            t,c=solve(n+m,E,10,min(5,max(.1,T0-time.monotonic()-.1)))
            h=record('colouring10',c)
            (D/('bank-relay-reserve.json' if t=='SAT' else 'bank-relay-needs-upper.json')).write_text(json.dumps(h));save('literal-candidate');return
        if s=='SAT' and allfive and not (D/'all-five-rim-control.json').exists():
            (D/'all-five-rim-control.json').write_text(json.dumps(record('colouring9',w)))
        if s=='SAT' and (best is None or score>best):
            best=score;(D/'best-literal.json').write_text(json.dumps(record('colouring9',w)))
        if K['new-assemblies']%32==0:save('running')
    save('bounded');print(dict(K),dict(O),best,flush=True)
if __name__=='__main__':main()
