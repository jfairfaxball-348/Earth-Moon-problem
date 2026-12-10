from pathlib import Path
from itertools import combinations
import json,subprocess,sys
from rotation import rotation,e

HERE=Path(__file__).resolve().parent
PARENT=HERE.parent/'2026-12-10-two-name-spare-readout'
if not PARENT.exists():PARENT=HERE.parent/'native-two-name-readout-package'
subprocess.run([sys.executable,str(PARENT/'verify.py')],check=True)
S=json.loads((PARENT/'certificate.json').read_text())
D=json.loads((HERE/'certificate.json').read_text());B=D['bank']
def edges(d):
    return [set(map(tuple,p))for p in d['pages']]
def K(V):
    return set(combinations(sorted(V),2))
P=edges(B);F=P[0]|P[1];src=set.union(*edges(S))
assert F==src|{(15,22)} and not P[0]&P[1] and B['n']==24
assert sum(map(len,P))==118
for p,rot in zip(P,B['rot'],strict=True):rotation(rot,p)
assert set(map(tuple,B['ghost_edges']))=={(2,15),(22,23)}
for p,rot in zip(P,B['ghost'],strict=True):rotation(rot,p|{(2,15),(22,23)})
w=next(w for w in S['words']if w[22]!=w[15])
assert all(w[u]!=w[v]for u,v in F)
assert w[11]==w[13]==w[2] and w[22]==w[16] and w[23]==w[15]
# The parent gives {colour22, colour23} = {colour15, colour16}
# when the trigger agrees. The selector fixes the assignment.
K8=set(S['K']);five_input_patterns={(15,16),(15,22),(23,16),(23,22)}
def max_clique(V,G):
    Q={u:{a if b==u else b for a,b in G if u in (a,b)}for u in V}
    def visit(U):
        s=0
        for v in sorted(U):
            if 1+len(U&Q[v])>s:s=max(s,1+visit(U&Q[v]))
            U.remove(v)
        return s
    return visit(set(V))
sigs=set()
for T in D['targets']:
    spare_other=T['index'];C1=K8-{15,16,spare_other};V={24,25,26}
    assert len(C1)==5 and spare_other in (14,17)
    roles=[tuple(u)for u in T['roles']];assert len(roles)==len(set(roles))==3 and set(roles)<=five_input_patterns
    sigs.add((spare_other,tuple(roles)))
    G=F|K(V)|{e(z,u)for z,p in zip(sorted(V),roles,strict=True)for u in C1|set(p)}
    assert G==set(map(tuple,T['origin'])) and len(G)==142
    # With 11=13, the five names and either representative of each
    # selected name use seven distinct hues. All three new sites
    # are then restricted to exactly the two hues left and form K3.
    # Accordingly the equality quotient is not nine-colourable.
    M={int(u):v for u,v in T['fold'].items()}
    assert M=={u:u if u<=12 else (11 if u==13 else u-1)for u in range(27)}
    E={e(M[u],M[v])for u,v in G}
    assert len(E)==141 and E==set(map(tuple,T['edges'])) and T['n']==26
    w=T['proper10'];assert len(w)==26 and set(w)==set(range(10))
    assert all(w[u]!=w[v]for u,v in E)
    assert max_clique(range(26),E)==8
    # Literal linking certificate in the old part of every target.
    apex,miss=M[11],M[2];Y=set(map(M.get,range(8)));Z=set(map(M.get,K8))
    assert apex not in Y|Z and not Y&Z and miss in Y
    assert K(Y)|K(Z)<=E
    assert {e(apex,v)for v in Y-{miss}}<=E and e(apex,miss)not in E
    assert all(e(apex,v)in E or e(miss,v)in E for v in Z)
assert len(sigs)==8
print('native exact-nine oriented bank; eight exactly-ten equality quotients excluded by two linked K9 certificates')
