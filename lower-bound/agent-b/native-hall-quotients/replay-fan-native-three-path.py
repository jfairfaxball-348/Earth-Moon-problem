"""Run with reader-triangle.json compact-active-core.json fan-native-three-path.json."""
import itertools as I,json,sys,networkx as nx
from pathlib import Path
f,b,g=(json.loads(Path(p).read_text())for p in sys.argv[1:])
old=f['n'];assert old==31 and g['n']==34
E={tuple(e)for e in f['edges']};D={tuple(e)for e in g['edges']}
P,Q=[[set(map(tuple,p))for p in z['pages']]for z in (f,g)]
assert all(a<=r for a,r in zip(P,Q)) and Q[0]|Q[1]==D and not Q[0]&Q[1]
assert all(nx.check_planarity(nx.Graph(sorted(p)))[0]for p in Q)
assert max(map(len,nx.find_cliques(nx.Graph(sorted(D)))))==7
assert len(D)==175
T=g['taps'];assert list(map(len,T))==[8,7,8] and all(len(set(s))==len(s) and min(s)>=0 and max(s)<old for s in T)
B={(31,32),(32,33)}
assert D==E|{(a,old+i)for i,s in enumerate(T)for a in s}|B
out=g['word9'];assert len(out)==34 and set(out)==set(range(9)) and all(out[u]!=out[v]for u,v in D) and g['status']=='CONTROL'
w=g['blocked'];assert len(w)==old and all(0<=k<9 for k in w) and all(w[u]!=w[v]for u,v in E)
assert all(len({w[m[v]]for v in b['ports']})==3 for m in f['maps'])
L=[set(range(9))-{w[u]for u in s}for s in T]
assert list(map(len,L))==[1,2,1] and L[0]!=L[2] and L[1]==L[0]|L[2]
assert [sum(all(q[u-old]!=q[v-old]for u,v in B-{e})for q in I.product(*L))for e in sorted(B)]==[1,1]
assert not any(a!=b!=c for a,b,c in I.product(*L))
print('34/175', list(map(len,Q)), 'exact-nine K8-free; both path edges are essential to the old-word rejection.')
