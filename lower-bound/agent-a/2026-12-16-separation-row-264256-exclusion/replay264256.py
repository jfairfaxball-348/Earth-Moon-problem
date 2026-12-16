"""Regenerate the labelled Boolean model and check the pure RUP subtrace."""
import argparse,base64,gzip,hashlib,importlib.util,json
from pathlib import Path
ROOT=Path(__file__).resolve().parent

def imp(path,name):
    s=importlib.util.spec_from_file_location(name,path)
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

class RUP:
    def __init__(self,C,n):
        self.C=[];self.w=[[]for _ in range(2*n+1)];self.units=[];self.a=[0]*(n+1);self.Z=[]
        for z in C:self.add(z)
    def add(self,z):
        q=list(dict.fromkeys(z)); i=len(self.C);self.C.append(q)
        if len(q)<=1:self.units.append(q)
        else:
            self.w[q[0]].append(i);self.w[q[1]].append(i)
    def val(self,x):return self.a[x] if x>0 else -self.a[-x]
    def shove(self,x):
        if self.a[abs(x)]:return self.val(x)>0
        self.a[abs(x)]=1 if x>0 else -1;self.Z.append(x)
        return True
    def bad(self,q):
        for x in self.Z:self.a[abs(x)]=0
        self.Z.clear()
        for x in q:
            if not self.shove(-x):return True
        for u in self.units:
            if not u or not self.shove(u[0]):return True
        for x in self.Z:
            w=self.w[-x];k=0
            while k<len(w):
                i=w[k];L=self.C[i]
                if L[0]!=-x:L[0],L[1]=L[1],L[0]
                assert L[0]==-x
                y=L[1]
                if self.val(y)>0:k+=1;continue
                s=2
                while s<len(L)and self.val(L[s])<0:s+=1
                if s<len(L):
                    L[0],L[s]=L[s],L[0];self.w[L[0]].append(i)
                    w[k]=w[-1];w.pop();continue
                if not self.shove(y):return True
                k+=1
        return False

def trace(packet):
    b=gzip.decompress(base64.b64decode(packet));s=0;k=0;q=[]
    for x in b:
        s|=(x&127)<<k
        if x&128:k+=7;continue
        if not s:yield q;q=[]
        else:q.append(-s//2+1 if s&1 else s//2)
        s=k=0
    assert not q and not s and not k

def run(group,prev,output):
    import sys
    sys.path.insert(0,str(prev))
    base=imp(prev/'model.py','firstrow')
    local=imp(ROOT/'cyclic-order.py','cyclic_order')
    d=base.read(group);E=sorted(map(tuple,d['edges']))
    digest=hashlib.sha256(json.dumps(E,separators=(',',':')).encode()).hexdigest()
    assert digest=='5df9d71becc90ffde9c4afb9ff902993f1f5ccd55295a9491b75b17b07b7e6b5'
    record=dict(mask=264256,steps=[],cuts=[])
    n,C=base.cnf(d,record,base.read(prev/'core.json'))
    T=base.build(24,E,set(),60)
    n,A=local.extend(E,T['faces'],T['J'],T['I'],n)
    _,Q=base.P.state(d,264256)
    n,B,components=local.connect_pinned(E,T['J'],Q[1],n)
    C+=A+B
    assert len(set(components))==2 and len(B)==3 and len(C)==51925
    if output:output.write_text(f'p cnf {n} {len(C)}\n'+''.join(' '.join(map(str,q))+' 0\n'for q in C))
    data=json.loads((ROOT/'proof264256.json').read_text())
    used=data['used'];assert used==sorted(set(used)) and len(used)==1445
    assert all(0<=i<len(C)for i in used)
    replay=RUP([C[i]for i in used],n)
    for i,q in enumerate(trace(data['rup']),1):
        assert all(1<=abs(j)<=n for j in q)and (bool(q) if i<2123 else not q)
        assert replay.bad(q),f'failed RUP at line {i}'
        replay.add(q)
    assert i==2123
    print('VERIFIED: mask 264256 cannot split, 1,445 active base clauses and 2,123 pure RUP additions.')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('group',type=Path);p.add_argument('prior_1494',type=Path);p.add_argument('--cnf',type=Path)
    a=p.parse_args();run(a.group,a.prior_1494.resolve(),a.cnf)
