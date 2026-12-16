# Run with graft-59.json and this PR's files in the same directory.
from replay import get,check,lists,cuts,e
from pathlib import Path
import json,sys
parent=json.loads(Path(sys.argv[1]).read_text())
B,BP=check(parent)
D=get('b-five-core.json');A,AP=check(D)
O=D['old_labels'];M={u:v for v,u in enumerate(O)}
X=set(map(tuple,D['removed_duplicate_taps']))
assert O==list(range(59))+[62,65,59,66,63] and X=={(11,59)}
assert AP==[{e(M[u],M[v])for u,v in P-X if u in M and v in M}for P in BP]
assert len(A)==333 and list(map(len,AP))==[164,169]
assert D['blocked_parent']==parent['reference'][:59]
T={(u,v)for u,v in A if u>=59}
assert T=={(v,v+1)for v in range(59,63)}
rows={u:sorted(v for v in range(59)if (v,u)in A)for u in range(59,64)}
assert all(len(rows[u])+sum(u in edge for edge in T)==9 for u in rows)
w=D['blocked_parent'];L=lists(w,rows)
assert list(L.values())==[{3},{2,3},{0,2},{0,1},{1}]
assert cuts(D,T,rows,L,A)=={(59,60):3,(60,61):2,(61,62):0,(62,63):1}
print('B five-core: verified all four comparisons essential, 64/333, pages [164+169].')
