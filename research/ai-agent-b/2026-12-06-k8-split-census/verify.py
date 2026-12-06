"""Check every archived class, or re-enumerate all two-planar-page K8 splits."""
import argparse,collections,gzip,hashlib,itertools as it,json,math,warnings
from pathlib import Path
import networkx as nx

D=Path(__file__).resolve().parent
U=tuple(it.combinations(range(8),2))
def graph(n,E):
    G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(sorted(E));return G

def stamp(G):
    with warnings.catch_warnings():
       warnings.simplefilter('ignore')
       return (G.number_of_edges(),tuple(sorted(dict(G.degree()).values())),nx.weisfeiler_lehman_graph_hash(G))

def aut(G):
    m=sum(1 for _ in nx.algorithms.isomorphism.GraphMatcher(G,G).isomorphisms_iter())
    assert m and math.factorial(len(G))%m==0
    return m
def planar(n,E):return nx.check_planarity(graph(n,E))[0]
def main():
 p=argparse.ArgumentParser();p.add_argument('--full',action='store_true');a=p.parse_args()
 stats=json.loads((D/'audit.json').read_text());r=(D/'cores.json.gz').read_bytes()
 assert hashlib.sha256(r).hexdigest()==stats['compressed_atlas_sha256']
 H=json.loads(gzip.decompress(r))
 masks=H['red_masks'];swaps=H['complements'];weights=H['labelled_weights']
 assert len(masks)==len(set(masks))==len(swaps)==len(weights)==2198
 B=collections.defaultdict(list);G=[];h=collections.Counter();T=set(U)
 for i,raw in enumerate(masks):
    assert 0<raw<1<<len(U)
    E={e for j,e in enumerate(U) if raw>>j&1};Q=graph(8,E)
    assert nx.check_planarity(Q)[0] and planar(8,T-E)
    k=stamp(Q);assert not any(nx.is_isomorphic(Q,G[j]) for j in B[k]);B[k].append(i);G.append(Q)
    assert math.factorial(8)//aut(Q)==weights[i]
    h[len(E)]+=1
 assert sum(weights)==66121776 and dict(sorted((str(k),v) for k,v in h.items()))==stats['red_edge_histogram']
 for i,j in enumerate(swaps):
    assert 0<=j<len(G) and swaps[j]==i and nx.is_isomorphic(nx.complement(G[i]),G[j])
 self=sum(i==j for i,j in enumerate(swaps));assert self==10 and (len(swaps)+self)//2==1104
 print('Verified 2,198 ordered classes, 1,104 after swapping pages, 66,121,776 labelled ordered splits.')
 if not a.full:return
 # Exhaustiveness of the seven-vertex atlas follows from distinct
 # classes whose labellings add to the entire 2^21 graph universe.
 A=[Q for Q in nx.graph_atlas_g() if len(Q)==7];S=collections.defaultdict(list);mass=0
 assert len(A)==1044
 for Q in A:
    z=stamp(Q);assert not any(nx.is_isomorphic(Q,W) for W in S[z]);S[z].append(Q)
    mass+=math.factorial(7)//aut(Q)
 assert mass==2**21
 TN={e for e in T if max(e)<7};seen=set();counts=collections.Counter()
 for Q in A:
    E={tuple(sorted(e)) for e in Q.edges()}
    if not (nx.check_planarity(Q)[0] and planar(7,TN-E)):continue
    counts['viable_7_splits']+=1
    for k in range(8):
       if not 10<=len(E)+k<=18:continue
       for L in it.combinations(range(7),k):
          A0=E|{(v,7) for v in L};W=graph(8,A0)
          counts['labelled_extensions_checked']+=1
          if not nx.check_planarity(W)[0] or not planar(8,T-A0):continue
          counts['planar_extensions']+=1
          match=[j for j in B[stamp(W)] if nx.is_isomorphic(W,G[j])]
          assert len(match)==1;seen.add(match[0])
 assert len(seen)==len(G) and dict(counts)==stats['exhaustive_replay_counts']
 print('Independent full atlas and every one-vertex extension replayed.')
if __name__=='__main__':main()
