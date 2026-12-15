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
 # Edge-biconnected blocks by an edge-stack DFS, including bridge K2s.
 visited={};low={};stack=[];blocks=[]
 def dfs(u,parent):
    visited[u]=low[u]=len(visited)
    for v in sorted(A[u]&S):
        if v==parent:continue
        if v not in visited:
            stack.append((u,v));dfs(v,u);low[u]=min(low[u],low[v])
            if low[v]>=visited[u]:
                E0=[]
                while True:
                    e=stack.pop();E0.append(e)
                    if e==(u,v):break
                blocks.append({w for e in E0 for w in e})
        elif visited[v]<visited[u]:
            stack.append((u,v));low[u]=min(low[u],visited[v])
 dfs(min(S),None)
 for C in blocks:
    degrees=[len(A[u]&C)for u in C]
    if not (min(degrees)==len(C)-1 or len(C)%2==1 and set(degrees)=={2}):
        return dict(result='EXTENDS',via='non_Gallai_block',block=sorted(C))
 U=set()
 for C in blocks:
    W=set().union(*(q for q in blocks if q is not C));cut=W&C
    if len(cut)<=1:
        U=C-cut;break
 assert U
 N={u:A[u]&B for u in U}
 for a,b in itertools.combinations(sorted(U),2):
    if b in A[a] and N[a]!=N[b]:
        return dict(result='EXTENDS',via='end_block_lists_differ',vertices=[a,b],ninth_colour_vertices=[min(N[a]^N[b])])
 a=min(U);clique=(U if all(len(A[u]&U)==len(U)-1 for u in U)else {a,min(A[a]&U)})
 C=clique|N[a]
 assert len(C)>=9 and all(v in A[u]for u,v in itertools.combinations(C,2))
 return dict(result='HAS_K9',vertices=sorted(C)[:9])

if __name__=='__main__':
 print(json.dumps(screen(json.load(open(sys.argv[1]))),sort_keys=True))
