"""Native rail exchange and an exact-ten family with sparse monotone colour clauses."""
import argparse
from itertools import combinations, product
import json
from pathlib import Path
from rotation_replay import verify_pages

def edge(a,b):
    assert a!=b
    return tuple(sorted((a,b)))

def clique(U):
    return set(combinations(sorted(U),2))

def cross(U,V):
    return {edge(a,b) for a,b in product(U,V)}

def body(row,wide):
    if not wide:return clique(row)
    tri,rim=row[:3],row[3:]
    return clique(tri)|cross(tri,rim)|{edge(rim[j],rim[(j+1)%5])for j in range(5)}

def exchange():
    d=json.loads(Path(__file__).with_name('exchanged_donor.json').read_text())
    F=set.union(*verify_pages(d));Q=set.union(*verify_pages(d['source']))
    old=d['source']['old_labels'];a,b=d['source']['fold']
    S={v:i if i<b else a if i==b else i-1 for i,v in enumerate(old)}
    assert set(old)==set(range(26))-{2,10,18} and d['source']['fold']==[9,20]
    rails=[(8,9),(16,17),(24,25)]
    def E(a,b):return edge(S[a],S[b])
    X={(0,1)}|clique(u for u,v in rails)|clique(v for u,v in rails)
    for u,v in rails:
        L=range(u-5,u)
        X|=clique(L)|cross(L,[0,1,u,v])|{edge(1,u),edge(0,v),edge(u,v)}
    assert {E(*q)for q in X}==Q
    deleted=E(9,25);inserted=E(0,16)
    assert list(deleted)==d['removed'] and list(inserted)==d['added']
    assert F==Q-{deleted}|{inserted} and len(F)==104
    w=d['word9'];assert len(w)==22 and len(set(w))==9 and all(w[a]!=w[b]for a,b in F)
    # Every row needs a U or V rail matching the respective anchor in eight colours.
    # Row 1 must have V because its U match is blocked by the new literal edge.
    # The two other V sites are both adjacent to V_1, so those rows would
    # both need U; their U sites are adjacent. Thus there is no eight-word.
    print('exchanged native donor',d['n'],len(F),d['removed'],d['added'])

def build(l,m,t,wide=False):
    assert l>=3 and m>=3 and l%2 and m%2 and t>=0
    R=l+m+t-1
    shared=2 if wide else 3
    width=10 if wide else 7
    a,b=0,1
    anchor_apex=set(range(shared))
    group=[list(range(shared+width*i,shared+width*(i+1)))for i in range(R)]
    cyc1=list(range(l));corridor=[0]+list(range(l,l+t))
    cyc2=[corridor[-1]]+list(range(l+t,R))
    clauses=[]
    for cycle,start in [(cyc1,0),(cyc2,1-(t%2))]:
        clauses.extend((u,cycle[(i+1)%len(cycle)],start^(i%2))for i,u in enumerate(cycle))
    clauses.extend((u,v,1^(i%2))for i,(u,v)in enumerate(zip(corridor,corridor[1:])))
    assert len(clauses)==R+1
    F=clique(anchor_apex)
    for group0 in group:
        u,v=group0[-2:]
        F|=body(group0[:-2],wide)|cross(group0[:-2],anchor_apex|{u,v})
        F|={edge(b,u),edge(a,v),edge(u,v)}
        if not wide:F|={(2,u),(2,v)}
    for i,j,c in clauses:F.add(edge(group[i][-2+c],group[j][-2+c]))

    # 2-SAT proof: at the first centre choice 0 propagates round the
    # first odd cycle to a conflict. Choice 1 propagates across corridor
    # to choice (1 XOR parity(t)), forbidden by the second odd cycle.
    # Every row needs at least one choice; if it has both select either.
    # Conversely the two geometric rails are separately forests here,
    # so an explicit ten-word can give each rail class its own two hues.
    word=[0,1]+([] if wide else [9])+[-1]*(R*width)
    for c in (0,1):
        N={i:set()for i in range(R)}
        for i,j,k in clauses:
            if c==k:N[i].add(j);N[j].add(i)
        done={}
        for i in range(R):
            if i in done:continue
            done[i]=0;S=[i]
            for u in S:
                for v in N[u]:
                    if v not in done:done[v]=1-done[u];S.append(v)
                    assert done[u]!=done[v]
        for i in range(R):word[group[i][-2+c]]=2+2*c+done[i]
    for L in group:
        colours=sorted(set(range(10))-{word[v]for v in anchor_apex|set(L[-2:])})
        if wide:
            for v,c in zip(L[:-2],colours[:3]+[colours[-3+i]for i in [0,1,0,1,2]]):word[v]=c
        else:
            for v,c in zip(L[:-2],colours):word[v]=c
    n=width*R+shared
    assert len(word)==n and len(set(word))==10 and all(word[u]!=word[v]for u,v in F)
    assert len(F)==(59*R+2 if wide else 41*R+4)
    return dict(n=n,edges=sorted(F),word10=word,rows=group,clause_graph=clauses,wide=wide,shape=[l,m,t])

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--shape',nargs=3,type=int,default=(3,3,0),metavar=('ODD','ODD','PATH'))
    p.add_argument('--wide',action='store_true')
    p.add_argument('--out',type=Path)
    args=p.parse_args()
    exchange()
    d=build(*args.shape,args.wide)
    if len(d['rows'])<=16:
        assert not any(all(not(z[u]==z[v]==c)for u,v,c in d['clause_graph'])
                       for z in product((0,1),repeat=len(d['rows'])))
    print('exact-ten topology only',d['n'],len(d['edges']),d['shape'],'wide' if args.wide else 'coned')
    if args.out:args.out.write_text(json.dumps(d)+'\n')
if __name__=='__main__':main()
