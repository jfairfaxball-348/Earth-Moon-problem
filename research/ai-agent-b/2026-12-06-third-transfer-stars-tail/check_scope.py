"""Independently check the no-overlap suffix of the feasible triple atlas."""
import argparse,gzip,json
from pathlib import Path
def read(p):return json.loads(gzip.decompress(Path(p).read_bytes()))
def main():
    p=argparse.ArgumentParser();p.add_argument('suffix');p.add_argument('triples');p.add_argument('earlier',nargs=2)
    a=p.parse_args();z=read(a.suffix);t=read(a.triples);Q=[read(f) for f in a.earlier]
    x=z['root'];assert all(y['root']==x for y in Q) and t['state']=='complete'
    A=[set(map(tuple,x[f'edges_part{j}'])) for j in (1,2)]
    E=sorted(A[0]|A[1]);I={e:i for i,e in enumerate(E)}
    Z=[tuple(q) for q in t['feasible_moves']]
    U=[{tuple(sorted(I[tuple(e)] for j,e in r['moves'])) for r in q['rows'] if len(r['moves'])==3} for q in Q]
    assert len(Z)==983 and len(set(Z))==len(Z) and list(map(len,U))==[27,367]
    assert not U[0]&U[1] and set.union(*U)<=set(Z)
    S=[J for J in Z if J not in U[0] and J not in U[1]]
    assert len(S)==589
    expect=[[[(0 if E[i] in A[0] else 1),list(E[i])] for i in J] for J in S]
    R=z['rows'];assert R and not R[0]['moves'] and len(R)<=590
    if [r['moves'] for r in R[1:]]!=expect[:len(R)-1]:raise AssertionError('scope not a suffix prefix')
    print('new triple splits',len(R)-1,'total covered',len(R)-1+394,'still outside archives',590-len(R))
if __name__=='__main__':main()
