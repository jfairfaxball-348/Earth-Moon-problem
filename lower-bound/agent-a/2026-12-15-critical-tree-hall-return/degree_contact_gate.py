"""Colour screen: input n, edges, and certified vertex-critical 9-donor labels.
The outside graph must be nonempty and connected and all its degrees at most 9.
"""
import itertools,json,sys

def screen(g):
 B=set(g['donor']);V=set(range(g['n']));S=V-B
 assert B and S and B<=V
 A=[set()for _ in V]
 for a,b in g['edges']:
    assert 0<=a<b<len(V)
    A[a].add(b);A[b].add(a)
 todo=[min(S)]; W=set(todo)
 for u in todo:
    for v in sorted((A[u]&S)-W):
        W.add(v);todo.append(v)
 assert W==S and max(len(A[u])for u in S)<=9
 for u in sorted(S):
    if len(A[u])<9:return dict(result='EXTENDS',via='degree_slack',site=u)
    for a,b in itertools.combinations(sorted(A[u]&B),2):
        if b not in A[a]:
            return dict(result='EXTENDS',via='monochromatic_independent_pair',site=u,ninth_colour_vertices=[a,b])
 for u in sorted(S):
    if len(A[u]&B)>=8:
        return dict(result='HAS_K9',vertices=[u]+sorted(A[u]&B)[:8])
 return dict(result='NO_CERTIFICATE')

if __name__=='__main__':
 print(json.dumps(screen(json.load(open(sys.argv[1]))),sort_keys=True))
