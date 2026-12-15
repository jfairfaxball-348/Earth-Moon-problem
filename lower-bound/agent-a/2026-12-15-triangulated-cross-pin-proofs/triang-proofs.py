import json,sys
from itertools import combinations
from pathlib import Path
def e(a,b):return tuple(sorted((a,b)))
def sub(K):
    N={}
    for a,b in K:N.setdefault(a,set()).add(b);N.setdefault(b,set()).add(a)
    while (x:=next((u for u in N if len(N[u])==2),None))is not None:
        u,v=N.pop(x)
        if v in N[u]:return False
        N[u].remove(x);N[v].remove(x);N[u].add(v);N[v].add(u)
    S=set(N)
    if len(S)==5:return all(N[u]==S-{u}for u in S)
    if len(S)!=6:return False
    U=N[min(S)]
    return len(U)==3 and all(N[u]==(S-U if u in U else U)for u in S)
def state(D,mask):
    E=set(map(tuple,D['edges']))
    assert D['n']==24 and len(E)==126 and D['anchors']==[0,7,3]
    assert not mask>>7&1 and sum(mask>>v&1 for v in (6,14,21))==1
    L={u for u in range(24)if mask>>u&1}|{7};R=(set(range(24))-L)|{7}
    assert sum(min(3*len(S)-6 if len(S)>=3 else len(S)*(len(S)-1)//2,sum(a in S and b in S for a,b in E))for S in [L,R])==60
    pins={z for z in E if 7 not in z and (mask>>z[0]^mask>>z[1])&1}
    return E,[set(),pins]
def face_pairs(E,t):
    a,b=t
    L=[{e(a,v),e(b,v),t}for v in range(24)if {e(a,v),e(b,v)}<=E]
    return [A|B for A,B in combinations(L,2)]
def replay(D,record):
    E,P=state(D,record['mask'])
    cuts=[set(map(tuple,c))for c in record['cuts']]
    assert all(k<=E and sub(k)for k in cuts)
    count={'opposite':0,'face-pair':0,'absent':0}
    for typ,q,target,why in record['steps']:
        q=tuple(q);target=set(map(tuple,target))
        if typ=='opposite':
            assert q in E and q not in P[0]|P[1] and target=={q}
            p,k=why
            assert p in (0,1) and 0<=k<len(cuts)and cuts[k]<=P[p]|{q}
            P[1-p]|=target
        else:
            assert q in E and typ in ('face-pair','absent')
            pairs=face_pairs(E,q);p=1;live=[]
            assert len(pairs)==len(why)
            for a,k in zip(pairs,why):
                if k==-1:
                    assert a&P[0]
                elif k>=0:
                    assert k<len(cuts) and cuts[k]<=a|P[1]
                else:
                    assert k==-2 and not a&P[0];live.append(a)
            if typ=='face-pair':
                assert q in P[1]and live
                assert target==set.intersection(*live)-P[1] and target
            else:
                assert typ=='absent' and q not in P[1]and not live and target=={q};p=0
            P[p]|=target
        assert not P[0]&P[1]
        count[typ]+=len(target)
    print(record['mask'],'pins',[len(p)for p in P],count,'witnesses',len(cuts),file=sys.stderr)
    return P
if __name__=='__main__':
    D=json.loads(Path(sys.argv[1]).read_text())
    packets=json.loads(Path(__file__).with_name('triangle-pin-proofs.json').read_text())
    P={k['mask']:[sorted(x)for x in replay(D,k)]for k in packets}
    if '--emit' in sys.argv:print(json.dumps(P,separators=(',',':')))
