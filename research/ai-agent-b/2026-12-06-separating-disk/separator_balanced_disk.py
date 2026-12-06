"""Exact final small four-disk search when every port has two red spokes."""
import argparse,collections,itertools as it,json
from pathlib import Path
from fast_planarity import check as planar
from separator_outer_disk import edge
import networkx as nx

def within_split(n,E,S,U,r=None,trace=False):
    S=tuple(S);U=tuple(sorted(U));V=set(S)|set(U)
    ports=frozenset(e for e in E if set(e)<=set(S))
    inner=frozenset(it.combinations(U,2));all_cross=frozenset(edge(s,u) for s in S for u in U)
    assert len(U)==6 and len(S)==4 and len(ports)==4
    assert {e for e in E if set(e)<=V}==ports|inner|all_cross
    apex={(v,n) for v in S};all_mask=tuple(it.combinations(range(6),2))
    K=set();all_arrangements=0
    for a in it.product(all_mask,repeat=4):
       M=tuple(sorted(sum(1<<j for j in range(4) if i in a[j]) for i in range(6)))
       assert all(sum((x>>j)&1 for x in M)==2 for j in range(4))
       K.add(M);all_arrangements+=1
    result=collections.Counter({'labelled_port_profiles':all_arrangements,'port_profiles_up_to_bank_relabel':len(K)})
    feasible=[];rows=[]
    for profile in sorted(K):
       red_cross={edge(s,u) for u,x in zip(U,profile) for j,s in enumerate(S) if (x>>j)&1}
       blue_cross=all_cross-red_cross
       if not planar(V,blue_cross):
          result['nonplanar_blue_cross_profiles']+=1
          if trace:rows.append({'profile':profile,'status':'nonplanar_blue_cross'})
          continue
       result['planar_blue_cross_profiles']+=1
       T=collections.Counter()
       for L in it.combinations(sorted(inner),4):
          B=blue_cross|set(L);R=ports|red_cross|(inner-set(L))
          assert len(R)==23 and len(B)==20
          if not planar(V,B):
             T['blue_nonplanar']+=1
             continue
          if not planar(V|{n},R|apex):
             T['red_not_four_disk']+=1
             continue
          assert nx.check_planarity(nx.Graph(B))[0] and nx.check_planarity(nx.Graph(R|apex))[0]
          feasible.append({'profile':profile,'red':sorted(R),'blue':sorted(B)})
          T['full_local_biplanar']+=1
       for k,v in T.items():result[k]+=v
       if trace:rows.append({'profile':profile,'status':'checked_exact_residual','cases':dict(T)})
    return {'counts':dict(result),'feasible':feasible,'profiles':rows}
def main():
 p=argparse.ArgumentParser();p.add_argument('input');p.add_argument('--out',required=True)
 p.add_argument('--shore',nargs='+',type=int,required=True);p.add_argument('--ports',nargs=4,type=int,required=True)
 a=p.parse_args();D=Path(a.out);D.mkdir(exist_ok=True);H=json.load(open(a.input));n=H['n'];E=set(map(tuple,H['edges']))
 r=within_split(n,E,a.ports,a.shore,trace=True)
 (D/'balanced-local.json').write_text(json.dumps(r,separators=(',',':'))+'\n')
 print(r['counts'])
if __name__=='__main__':main()
