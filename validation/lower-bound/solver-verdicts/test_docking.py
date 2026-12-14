import networkx as nx
from docking import check,data
B={0,1,2,3};H={(0,1),(1,2),(2,3),(0,3),(0,2)}
ok,r=nx.check_planarity(nx.Graph(H));assert ok
R=[list(r.neighbors_cw_order(v))for v in sorted(B)]
E=H|{(v,4)for v in B}|{(1,5),(3,5)}
F,C,W,K,D=data(6,E,B,R)
assert W==[2,0] and len(D[0])==len(D[1])==1 and D[0]==D[1]
assert check(6,E,B,R)[0]=='EXCLUDED'
assert not nx.check_planarity(nx.Graph(E))[0]
G=(E-{(3,5)})|{(0,5)}
assert nx.check_planarity(nx.Graph(G))[0]
assert check(6,G,B,R)[0]=='PASSES'
J=H|{(v,u)for v in (0,1,3)for u in (4,5)}
assert check(6,J,B,R)[0]=='EXCLUDED' and not nx.check_planarity(nx.Graph(J))[0]
print('fixed docking examples verified: interleaved contacts excluded despite enough slack; native comparison control passes')
