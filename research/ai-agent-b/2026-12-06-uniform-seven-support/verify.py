"""Exact side-palette check of the triangle-free four-vertex supports for a 7-chromatic outside."""
import argparse,collections,itertools as it,json,time
from pathlib import Path
from functools import lru_cache
def dump(p,x):
 Path(p).write_text(json.dumps(x,separators=(',',':'))+'\n')

def side(V,E,cut):
 V=sorted(V);I={v:i for i,v in enumerate(V)};N=[0]*len(V)
 for u,v in E:
    if u in I and v in I:N[I[u]]|=1<<I[v];N[I[v]]|=1<<I[u]
 order=sorted(range(len(V)),key=lambda i:(-N[i].bit_count(),i));P=[];A,B=[1<<I[v] for v in cut]
 def walk(i,blocks):
    if i==len(order):
       j=next(k for k,w in enumerate(blocks) if w&A);k=next(k for k,w in enumerate(blocks) if w&B)
       P.append((j!=k, tuple([blocks[j]] if j==k else [blocks[j],blocks[k]]),tuple(w for h,w in enumerate(blocks) if h not in (j,k))))
       return
    v=order[i];z=1<<v
    for k,w in enumerate(blocks):
       if w&N[v]:continue
       blocks[k]|=z;walk(i+1,blocks);blocks[k]^=z
    if len(blocks)<9:
       blocks.append(z);walk(i+1,blocks);blocks.pop()
 walk(0,[])
 @lru_cache(maxsize=None)
 def menu(S):
    Y=sum(1<<I[v] for v in S if v in I);res={}
    for i,(t,H,G) in enumerate(P):
       a=sum((1<<i) for i,U in enumerate(H) if U&Y);k=sum(bool(U&Y) for U in G)
       if (t,a) not in res or k<res[t,a][0]:res[t,a]=k,i
    return res
 def produce(S,i):
    Y=sum(1<<I[v] for v in S if v in I);t,H,G=P[i]
    labels=[*H,*sorted(G,key=lambda U:not bool(U&Y))]
    return {v:k for k,U in enumerate(labels) for i0,v in enumerate(V) if U>>i0&1}
 return menu,produce,len(P)

def main():
 p=argparse.ArgumentParser();p.add_argument('--atlas',required=True,type=Path);p.add_argument('--out',required=True,type=Path);a=p.parse_args()
 a.out.mkdir(parents=True,exist_ok=True);R=[]
 for f in sorted(a.atlas.glob('root-*.json')):
    x=json.load(open(f));n=x['n'];E={tuple(e) for e in x['old_edges']};cut=x['cut']
    A,pa,g=side(x['left'],E,cut);B,pb,h=side(x['right'],E,cut);keep=[];scan=0
    for S in it.combinations(range(n),4):
       if any(set(it.combinations(T,2))<=E for T in it.combinations(S,3)):continue
       if any(not (set(it.combinations(T,2))&E) for T in it.combinations(S,3)):continue
       scan+=1
       U,V=A(S),B(S)
       z,a0,b0=min(((u|v).bit_count()+max(a,b),i,j) for (t,u),(a,i) in U.items() for (t0,v),(b,j) in V.items() if t==t0)
       if z>=3:keep.append(S);continue
       L=pa(S,a0);R0=pb(S,b0)
       assert all(L[v]==R0[v] for v in cut)
       c=L|R0
       assert len(c)==n and max(c.values())<9 and all(c[u]!=c[v] for u,v in E) and len({c[v] for v in S})<=2
    row=dict(root=x['name'],triangle_free_supports_without_independent_triple=scan,palette_counts=[g,h],obstructing=len(keep))
    R.append(row);print(row,flush=True);dump(str(a.out/f.name),dict(**row,old_edges=sorted(E),supports=keep))
 assert dict(roots=R)==json.loads(Path(__file__).with_name('summary.json').read_text())
 dump(str(a.out/'status.json'),dict(roots=R))
if __name__=='__main__':main()
