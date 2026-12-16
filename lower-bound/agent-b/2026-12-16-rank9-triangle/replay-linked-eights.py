"""Replay the common-hue conflict, all boards, all pages, and the incomparable controls."""
import runpy
from pathlib import Path
R=Path(__file__).resolve().parent
G=runpy.run_path(str(R/'replay-rephased-fold.py'))
read=G['read'];geometry=G['geometry'];proper=G['proper'];edge=G['edge']
D=read(R.parent/'2026-12-15-sparse-dual-receivers'/'sparse134-donor.json')
B=read(R/'combined-fold-156.json')
H=read(R/'combined-remount-165.json')
X=edge(B['edges']);pair=(29,30)

def max_faces(J):
 A={(u,v)for u,p in enumerate(J)for v in p};lens=[]
 while A:
  u,v=start=min(A);f=[]
  while (u,v)in A:
   A.remove((u,v));f.append(u);r=J[v];u,v=v,r[(r.index(u)+1)%len(r)]
  assert (u,v)==start and len(set(f))==len(f)
  lens.append(len(f))
 return max(lens)
for R0 in [B['rot'],B['alternate_rot']]:
 assert [max_faces(J)for J in R0]==[4,4]

oldmaps=[]
targets=[]
for m in (172,173,174):
 C=read(R/f'linked-eights-{m}.json')
 F,Q=geometry(C,D)
 assert C['n']==31 and len(F)==m and pair in F
 Y={e for e in F if e[1]<29}
 assert Y==(X-{(13,27)} if m==172 else X if m==173 else X|{(2,22)})
 A=[{u for u,v in F if v==t and u<29}for t in pair]
 assert [sorted(z)for z in A]==C['neighbors'] and all(len(z)==8 for z in A)
 w=C['blocked_word'];proper(w,29,Y)
 L=[set(range(9))-{w[u]for u in a}for a in A]
 assert L==[{6},{6}]
 # Append the same colour at both ports: only the bridge is violated.
 proper(w+[6,6],31,F-{pair})
 if m==174:
  proper(C['comparison_ablation'],31,F-{(2,22)})
  assert C['comparison_ablation'][2]==C['comparison_ablation'][22]
  assert list(map(len,Q))==[87,87]
 oldmaps.append(Q);targets.append(F)
 print(m,list(map(len,Q)),sorted(Y-X),sorted(X-Y),'bridge alone rejects the literal word')
Q,P,S=oldmaps
def moves(A,B,F):return sorted((A[0]^B[0])&F)
assert moves(Q,P,targets[0])==[(12,25),(12,29),(22,25),(25,30)]
assert not moves(P,S,targets[1])
F=edge(H['edges'])
assert C['blocked_word'][2]!=C['blocked_word'][22]
proper(C['blocked_word']+[1],30,F)
u=C['final_only_word'];t=C['remount_only_word']
proper(u+C["final_only_extension"],31,targets[-1])
assert len({u[v]for v,z in F if z==29})==9
proper(t+[next(c for c in range(9)if c not in {t[v]for v,z in F if z==29})],30,F)
assert t[2]==t[22]
print('Remount 165 and linked-eights 174 are incomparable on old donor words.')
