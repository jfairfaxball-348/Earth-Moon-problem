"""Arguments: B #1418 compact-overlap-reader-NAND.json, its critical JSON, and A #1406 replay-four-folds.py."""
import itertools,json,runpy,sys
from pathlib import Path
R=Path(__file__).parent
def read(f):return json.loads(Path(f).read_text())
d,b=map(read,sys.argv[1:3]);faces=runpy.run_path(sys.argv[3])['faces']
def edge(a,b):return tuple(sorted((a,b)))
A={tuple(e)for e in d['edges']};P=[{tuple(e)for e in p}for p in d['pages']]
old=dict(zip(map(tuple,d['edges']),b['words']))
assert len(A)==98==len(old) and not b['noncritical']
for e,w in old.items():
 assert len(w)==20 and set(w)==set(range(8)) and w[e[0]]==w[e[1]] and all(w[u]!=w[v]for u,v in A-{e})
for f in ['hajos3.json','asym.json']:
 g=read(R/f);V=g['shared'];U=g.get('right',g.get('right_overlap'));m={int(i):j for i,j in g.get('m',g.get('map')).items()}
 ha,ta=map(tuple,(g.get('drops')or[g['left_edge'],g['right_edge']]))
 a,b0=g['a'],g['b'];x,y=V[0],U[0]
 assert ha==edge(x,a) and ta==edge(y,b0) and ha in A and ta in A
 assert all(e in A for q in [V,U]for e in itertools.combinations(sorted(q),2))
 assert all(edge(a,v)in A for v in V) and len(V)==3 and len(U)==3
 assert set(m)==set(range(20)) and len(set(m.values()))==20
 assert [m[i]for i in U]==V and set(range(20))&set(m.values())==set(V)
 E={tuple(e)for e in g['edges']};Q=[{tuple(e)for e in p}for p in g['pages']]
 F={edge(m[u],m[v]):(u,v)for u,v in A-{ta}}
 B=tuple(g['bridge']);A1=A-{ha};A2=set(F)
 assert E==A1|A2|{B} and len(E)==192 and Q[0]|Q[1]==E and not Q[0]&Q[1]
 assert g['n']==37 and B==edge(a,m[b0])
 for p,r in zip(Q,g['rot']):faces(37,p,r)
 L=[p.copy()for p in P];R0=[p.copy()for p in P]
 for q,move in zip((L,R0),g.get('opts',[None,None])):
    if move:
        i,v=move;v=tuple(v);q[i].remove(v);q[1-i].add(v)
 T=[(L[i]-{ha})|{edge(m[u],m[v])for u,v in R0[i^g['swap']]-{ta}}for i in (0,1)]
 for v,j in g.get('dup',g.get('duplicate',[])):T[j].remove(tuple(v))
 assert any(T[0]|({B}if j==0 else set())==Q[0] and T[1]|({B}if j==1 else set())==Q[1] for j in (0,1))
 assert not runpy.run_path(sys.argv[3])['clique8'](37,E)
 def combine(left,right,separate=False):
    t={right[i]:left[m[i]]for i in U}
    assert len(set(t.values()))==len(t) and all(t[right[i]]==left[m[i]] for i in U)
    if separate and right[b0] not in t:
        t[right[b0]]=next(c for c in range(8)if c not in t.values() and c!=left[a])
    t.update(zip(sorted(set(range(8))-t.keys()),sorted(set(range(8))-set(t.values()))))
    w=list(left)+[None]*17
    for i,v in m.items():
        if w[v] is not None:assert w[v]==t[right[i]]
        else:w[v]=t[right[i]]
    return w
 cases=[0]*4;allwords=[]
 for f0 in sorted(E):
    if f0==B:w=combine(old[ha],old[ta]);cases[0]+=1
    elif f0 in A1&A2:w=combine(old[f0],old[F[f0]],True);cases[1]+=1
    elif f0 in A1:w=combine(old[f0],old[ta]);cases[2]+=1
    else:w=combine(old[ha],old[F[f0]]);cases[3]+=1
    assert len(w)==37 and set(w)==set(range(8)) and all(w[u]!=w[v]for u,v in E-{f0}) and w[f0[0]]==w[f0[1]]
    allwords.append(w)
 w=combine(old[ha],old[ta]);w[a]=8
 assert w==g['word9'] and all(w[u]!=w[v]for u,v in E)
 assert cases==[1,3,94,94]
 print(f, [len(q)for q in Q], '192 verified edge-deletion words', cases)
