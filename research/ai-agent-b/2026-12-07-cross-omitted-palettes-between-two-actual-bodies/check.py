import base64,gzip,itertools as it,json
from pathlib import Path
import networkx as nx
P=Path(__file__).resolve().parent
def e(u,v):return tuple(sorted((u,v)))
def es(f):return {e(*w)for w in f}
def K(S):return {e(u,v)for u,v in it.combinations(S,2)}
def read(f):return json.loads(gzip.decompress(base64.b64decode(f.read_text())))
def exact_body(D,n,neutral=None):
    if neutral:
        old=es(neutral['old']);exact_body(old,n)
        assert n==19
        kind=neutral['kind']
        h,S=(2,set(range(12,19)))if kind=='lobe-on-root-equality' else (11,set(range(1,11)))
        assert kind in ('lobe-on-root-equality','root-on-lobe-equality')
        E=old.copy()
        for u,v in neutral['spokes']:
            a,b=e(*u),e(*v);assert 0 in a and a in E and b not in E
            w=next(x for x in a if x!=0);assert w in S and w!=h and b==e(h,w)
            E=(E-{a})|{b}
        assert E==D
        return
    assert n in (19,27)
    Q={f for f in D if max(f)<11}|{(0,2)}
    H=nx.Graph(sorted(Q));U={u for u,k in H.degree if k==10};V=H.subgraph(set(H)-U)
    assert len(U)==6 and len(V)==5 and nx.is_connected(V)and all(k==2 for u,k in V.degree)
    F=(Q-{(0,2)})|(K([0,*range(11,19)])-{(0,11)})|{(2,11)}
    if n==27:F=(F-{(2,11)})|(K([11,*range(19,27)])-{(11,19)})|{(2,19)}
    assert F==D
def check(z):
    q=z['target'];P=q['probe'];n=q['n'];E=es(q['edges']);word=q['colouring10'];C=es(q['cross_edges']);R=[];B=[];N=[]
    assert P==0 and len(word)==n and set(word)<=set(range(10))and all(word[a]!=word[b]for a,b in E)
    for v,W,D,h,N0 in zip(q['donor_sizes'],q['maps'],q['bodies'],q['omits'],q.get('neutral',[None,None]),strict=True):
        D=es(D);exact_body(D,v,N0)
        assert len(W)==len(set(W))==v+1 and W[v]==P
        X=es([e(W[a],W[b])for a,b in D])
        B.append(X|{e(P,W[a])for a in range(v)if a not in h})
        R.append({W[a]for a in h if e(P,W[a])not in E});N.append(set(W))
    assert E==B[0]|B[1]|C and C=={e(u,v)for u,v in it.product(*R)}
    assert N[0]|N[1]==set(range(n)) and R[0].isdisjoint(R[1])
    J=z['quotient_map'];n1=z['n'];word=z['colouring9'];S=[es(z[f'edges_part{i}'])for i in(1,2)];X=[es(W)for W in z['cross_bank_edges']]
    assert len(J)==len(word)==n1 and not S[0]&S[1]and set(J)==set(range(n))
    assert len(E)==sum(map(len,S)) and E=={e(J[u],J[v])for W in S for u,v in W}
    Y=[q['maps'][0][u]for u,v,k in q['hits']];assert len(set(Y))==len(Y) and N[0]&N[1]=={0,*Y}
    for u,v,k in q['hits']:assert q['maps'][0][u]==q['maps'][1][v]
    Y=[u for u in Y if J.count(u)==1]
    if z.get('check_common_probe_real'):assert J.count(0)==1
    for W,F in zip(S,X,strict=True):
        assert F<=W
        G=nx.Graph(sorted(W));G.add_nodes_from(range(n1));a,R0=nx.check_planarity(G);assert a;R0.check_structure()
        assert set(word)<=set(range(9)) and all(word[u]!=word[v]for u,v in W)
    assert {e(J[u],J[v])for W in X for u,v in W}==C
    D={v for W in S for f in W-set.union(*X)for v in f}
    actual=sum(u in D and v in D for W in X for u,v in W)
    print(n,len(E),'exact ten;',n1,list(map(len,S)),'proper nine;',Y,'genuinely coalesced donor roles;','probe reps',J.count(0),actual,'direct body-to-body cross edges')
if __name__=='__main__':
    for f in sorted(P.glob('exact-*.json.gz.b64')):check(read(f))
