"""Rebuild a necessary planar layer assignment CNF after checking each nonplanarity clause."""
from itertools import combinations
from pathlib import Path
import base64,hashlib,json,struct,sys,zlib
from kuratowski_replay import edge,kuratowski

D=Path(__file__).resolve().parent
V=set(range(11))
H=set(combinations(sorted(V),2))-{(0,3),(0,4),(1,3),(1,4),(2,3),(2,5)}
force1={e for e in H if 4 in e}
ordered=sorted(H)
X={f:i+1 for i,f in enumerate(sorted(H-force1))}

def build():
    F=[];top=len(X)
    def atmost(L,k):
        nonlocal top
        opp={v for v in L if v>0 and -v in L}
        k-=len(opp);L=[v for v in L if abs(v)not in opp]
        assert len(set(map(abs,L)))==len(L)
        if k<0:F.append([]);return
        if k>=len(L):return
        old={}
        for i,x in enumerate(L,1):
            new={}
            for j in range(1,min(i,k+1)+1):
                top+=1;s=top;new[j]=s
                if j in old:F.append([-old[j],s])
                if j==1:F.append([-x,s])
                elif j-1 in old:F.append([-old[j-1],-x,s])
            old=new
        F.append([-old[k+1]])

    # Sheet 0 has an isolated site and <=24 edges; sheet 1 has <=27.
    atmost(list(X.values()),24)
    atmost([-v for v in X.values()],27-len(force1))
    # Identical interchangeable vertices may be sorted by degree in sheet 1.
    for u,v in [(0,1),(6,7),(7,8),(8,9),(9,10)]:
        A=[-z for f,z in X.items()if u in f];B=[z for f,z in X.items()if v in f]
        atmost(A+B,len(B)+sum(v in f for f in force1)-sum(u in f for f in force1))
    rows=json.loads((D/'witnesses.json').read_text())
    for h,packed in enumerate(rows['packed_by_sheet']):
        raw=zlib.decompress(base64.b64decode(packed))
        assert len(raw)%7==0
        checked=set()
        for i in range(0,len(raw),7):
            mask=int.from_bytes(raw[i:i+7],'little')
            assert mask>>len(ordered)==0
            W={f for j,f in enumerate(ordered)if mask>>j&1}
            assert kuratowski(W)
            if h==0:assert not W&force1
            c=tuple(sorted((2*h-1)*X[f]for f in W if f in X))
            assert c not in checked
            checked.add(c)
        assert len(checked)==rows['clause_counts'][h]
        F.extend(sorted(checked))
        print(f'Sheet {h}: checked {len(checked)} Kuratowski clauses.')
    return top,F

def run():
    n,F=build()
    output=(f'p cnf {n} {len(F)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in F)).encode('ascii')
    digest=hashlib.sha256(output).hexdigest()
    expected=json.loads((D/'witnesses.json').read_text())['cnf_sha256']
    assert digest==expected
    dst=Path(sys.argv[1])if len(sys.argv)>1 else Path('master.cnf')
    dst.write_bytes(output)
    print(n,len(F),digest)

if __name__=='__main__':run()
