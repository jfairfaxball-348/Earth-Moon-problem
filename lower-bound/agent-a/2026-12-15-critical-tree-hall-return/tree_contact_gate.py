"""Colour screen for a budgeted tree added to a CERTIFIED vertex-critical 9-donor.

Input is a dict with n, edges and donor (list of vertex labels). Output is a
sufficient condition for nine-colourability, never a geometric verdict.
"""
from itertools import combinations
import json,sys

def screen(d):
 n=d['n'];B=set(d['donor']);T=set(range(n))-B;A=[set()for _ in range(n)]
 assert B and T and B<=set(range(n))
 for u,v in d['edges']:
    assert 0<=u<v<n
    A[u].add(v);A[v].add(u)
 start=min(T);seen={start}; todo=[start]
 for u in todo:
    for v in sorted(A[u]&T-seen):seen.add(v);todo.append(v)
 assert seen==T and sum(len(A[u]&T)for u in T)==2*(len(T)-1)
 for u in sorted(T):
    total=len(A[u]);assert total<=9
    if total<9:return dict(result='EXTENDS',via='slack_at_tree_vertex',site=u)
 groups=[(b,)for b in sorted(B)]
 groups += [(u,v)for u,v in combinations(sorted(B),2)if v not in A[u]]
 for group in groups:
    S=T-set().union(*(A[b]for b in group));U=set(S);pair=[]
    while len(U)>0:
        leaves=[u for u in U if len(A[u]&U)<=1];assert leaves
        u=min(leaves);F=A[u]&U
        if not F:
            return dict(result='EXTENDS',via=('singleton_hue'if len(group)==1 else 'independent_pair_hue')+'_without_perfect_matching',ninth_colour_vertices=group,missed=sorted(S),forced_pairs=pair,isolated=u)
        v=next(iter(F));U-={u,v};pair.append([u,v])
 return dict(result='NO_CERTIFICATE')

if __name__=='__main__':
 print(json.dumps(screen(json.load(open(sys.argv[1]))),sort_keys=True))
