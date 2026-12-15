"""Agent B: replay the two conditional reader palettes with no SAT solver."""
import itertools, json, sys

def edges(rows):
    R={tuple(e) for e in rows}
    assert len(R)==len(rows) and all(u<v for u,v in R)
    return R

def faces(R,P):
    todo={(u,v) for u,row in enumerate(R) for v in row}
    assert len(todo)==sum(map(len,R))
    assert todo=={(u,v) for a,b in P for u,v in ((a,b),(b,a))}
    pending=set(range(len(R))); comps=[]
    while pending:
        reached={pending.pop()}
        while True:
            ext=reached|{v for u in reached for v in R[u]}
            if ext==reached:break
            reached=ext
        pending-=reached
        comps.append(reached)
    results=[]
    while todo:
        start=min(todo);u,v=start;F=[]
        while (u,v) in todo:
            todo.remove((u,v));F.append(u)
            u,v=v,R[v][(R[v].index(u)-1)%len(R[v])]
        assert (u,v)==start
        results.append(F)
    for C in comps:
        if len(C)>1:
            assert len(C)-sum(len(R[i]) for i in C)//2+sum(f[0] in C for f in results)==2
    return results

A,D=[json.load(open(f,encoding='utf-8')) for f in sys.argv[1:]]
assert A['n']==25 and D['n']==27 and D['status']=='CONTROL'
base=[edges(P) for P in A['pages']]
pages=[edges(P) for P in D['pages']]
E=edges(D['edges'])
assert base[0]|base[1]==edges(A['edges'])
assert pages[0]|pages[1]==E and not pages[0]&pages[1]
assert [len(P) for P in pages]==[65,67]
for i,(P,R) in enumerate(zip(base,A['rot'])):
    F=faces(R,P)
    occupied=set()
    for j in range(2):
        r=D['reader_face_pairs'][j][i]
        turns={tuple(r[k:]+r[:k]) for k in range(len(r))}
        # Both consistent face orientations certify the same disk.
        ids=[k for k,b in enumerate(F) if tuple(b) in turns or tuple(reversed(b)) in turns]
        assert len(ids)==1 and ids[0] not in occupied
        occupied.add(ids[0])
        assert {u for u,v in pages[i] if v==25+j}<=set(r)
    assert {e for e in pages[i] if e[1]<25}==P
assert {(u,v) for u,v in E if v>=25}=={(u,25+j) for j,row in enumerate(D['reader_rows']) for u in row}
assert D['reader_rows']==[[0,10,11,12,13,14],[1,5,11,15,19,22]]
def proper(w):
    return len(w)==27 and set(w)<=set(range(9)) and all(w[u]!=w[v] for u,v in E)
assert proper(D['word9'])
def clique(C):
    assert set(itertools.combinations(sorted(C),2))<=E
L=set(range(1,8)); R=set(range(8,15));clique(L);clique(R)
assert {(0,v) for v in range(1,7)}<=E
for case in D['keys']:
    key=case['input']
    W=dict(zip(range(15,25),map(int,key)))
    hits=[{W[j] for j in W if (i,j) in E} for i in range(15)]
    covered=set.intersection(*hits);y=case['output_hue'];assert y==4
    # Both cliques use each uncovered hue once; 0 has hue y and matches 7.
    if key=='0012212033':
        assert covered=={0,2}
        # 1 can only be on right-wing site 8, and 9 is the sole
        # right-wing site available to 0: tap (10,20) steers off 11.
        assert {i for i in R if 1 not in hits[i]}=={8}
        assert {i for i in R if (0,i) not in E}=={9,11}
        # Since 11 can take y without list conflict in isolation, certify
        # the output choice by checking feasible independent clique lists.
        want=[{0,1,2},{1,4,5,6,7,8}]
    else:
        assert key=='0112202333' and covered=={2,3}
        # Left-wing hue 1 is forced at 1, and receiver 26 sees guard
        # hues 0,2,3 as well as the hinge's fixed fresh hue y.
        assert {i for i in L if 1 not in hits[i]}=={1}
        want=[set(range(9))-{4},{5,6,7,8}]
    C=set(range(9))-covered
    def cliq(words):
        S=sorted(words)
        for p in itertools.permutations(C):
            if all(c not in hits[i] for i,c in zip(S,p)):yield dict(zip(S,p))
    out=set()
    # Independent finite replay of both rectangles: two 7-clique
    # permutations, centre fixed, all actual core and receiver edges.
    coreE={(i,j) for i,j in E if j<15}
    right=list(cliq(R))
    for l in cliq(L):
        if l[7]!=y:continue
        for r in right:
            w0={0:y}|l|r
            if any(w0[i]==w0[j] for i,j in coreE):continue
            assert (w0[9]==y if key=='0012212033' else w0[11]==y)
            w0|=W
            palettes=[set(range(9))-{w0[u] for u in row} for row in D['reader_rows']]
            out.update(itertools.product(*palettes))
    assert out==set(itertools.product(*want))
    found=set()
    for a,b,w in case['reader_words']:
        assert proper(w) and w[0]==y and (a,b)==tuple(w[25:])
        assert ''.join(map(str,w[15:25]))==key
        found.add((a,b))
    assert found==out
    print(key, list(map(sorted,want)),len(out),'literal recorded pairs')
