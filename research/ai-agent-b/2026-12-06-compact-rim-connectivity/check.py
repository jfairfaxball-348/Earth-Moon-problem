"""Verify the rim-isolation refutation and the bank-isolation control."""
import argparse,itertools,json,gzip,hashlib
from pathlib import Path
import networkx as nx
from pysat.formula import IDPool
from pysat.card import CardEnc,EncType
from binary_proof import check_binary

def ed(u,v):return (min(u,v),max(u,v))

N=11
E={uv for uv in itertools.combinations(range(N),2) if uv[1]>=5 or uv[1]-uv[0] in (1,4)}

class Model:
    def __init__(self,v):
        self.v=v
        self.V=IDPool();self.x={e:self.V.id(e) for e in sorted(E)}
        self.F=[[-x] for e,x in self.x.items() if v in e]
        self.F.extend(CardEnc.atleast(list(self.x.values()),bound=23,vpool=self.V,encoding=EncType.seqcounter).clauses)
        self.F.extend(CardEnc.atmost(list(self.x.values()),bound=24,vpool=self.V,encoding=EncType.seqcounter).clauses)
        A=[{u for u in range(N) if ed(u,j) in E} for j in range(N)]
        for s in (-1,1):
            for R in itertools.combinations(range(N),5):
                H=set(itertools.combinations(R,2))
                if H<=E:self.F.append([-s*self.x[e] for e in sorted(H)])
            for S in itertools.combinations(range(N),3):
                W=set.intersection(*(A[u] for u in S))
                for U in itertools.combinations(sorted(W),3):
                    self.F.append([-s*self.x[ed(u,w)] for u in S for w in U])
        for a,b in itertools.combinations(set(range(N))-{v},2):
            p={a:b,b:a}
            O=[ed(p.get(i,i),p.get(j,j)) for i,j in self.x]
            if set(O)!=E:continue
            k=None
            for j,(u,w) in enumerate(zip(self.x,O)):
                x,y=self.x[u],self.x[w]
                if x==y:continue
                z=self.V.id(('lex',a,b,j))
                self.F.append(([-k] if k else [])+[-x,y])
                self.F.extend([[-z,-x,y],[-z,x,-y]])
                self.F.extend([[-z,k],[-k,-x,-y,z],[-k,x,y,z]] if k else [[-x,-y,z],[x,y,z]])
                k=z
    def cut(self,j,P,verify=True):
        assert P<=E and j in (0,1)
        if verify:assert not nx.check_planarity(nx.Graph(sorted(P)))[0]
        return [(-1 if j==0 else 1)*self.x[e] for e in sorted(P)]


def main():
    p=argparse.ArgumentParser()
    p.add_argument('checker');p.add_argument('--control-only',action='store_true')
    a=p.parse_args();d=Path(__file__).resolve().parent
    z=json.loads((d/'bank-control.json').read_text())
    A,B=[{tuple(e) for e in z[f'edges_part{k}']} for k in (1,2)]
    assert (z['n'],z['isolated'],len(A),len(B))==(11,5,24,26)
    assert A|B==E and not A&B and all(5 not in e for e in A)
    for H in (A,B):
        G=nx.Graph();G.add_nodes_from(range(11));G.add_edges_from(H)
        assert nx.check_planarity(G)[0]
    C=z['colouring9'];assert len(C)==11 and all(C[u]!=C[v] for u,v in E)
    print('literal bank isolation verified',flush=True)
    if a.control_only:return
    m=Model(0);ordered=sorted(E);raw=gzip.decompress((d/'rim-cuts.bin.gz').read_bytes())
    assert hashlib.sha256(raw).hexdigest()=='370ac601afd1ee7247d8ff145e7a2ba57b353b8fcc274e5581d6fc772f8426a9'
    assert len(raw)==7*35210
    seen=set()
    for i in range(0,len(raw),7):
        q=int.from_bytes(raw[i:i+7],'little')
        j=q>>50;H={e for k,e in enumerate(ordered) if q>>k&1}
        a0=tuple(m.cut(j,H));assert a0 not in seen;seen.add(a0)
    F=m.F+list(map(list,sorted(seen)));assert len(F)==47113
    r=check_binary(F,a.checker);print('rim isolation excluded:',r,flush=True)
if __name__=='__main__':main()
