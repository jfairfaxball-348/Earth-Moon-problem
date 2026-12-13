from pathlib import Path
import json
from rotation_replay import edge, verify_pages

for d in json.loads(Path(__file__).with_name('certificate.json').read_text()):
    P = verify_pages(d)
    E = P[0] | P[1]
    x, y = d['held']
    v = d['n'] - 1
    F = {e for e in E if v not in e}
    s = set(d['support'])
    assert len(s) == 9 and {x, y} <= s and (x, y) in F
    assert E - F == {edge(v, a) for a in s}
    q, w, w0 = (d[k] for k in ('old_rainbow_word', 'word9', 'held_equal_word'))
    assert len(q) == v and all(q[a] != q[b] for a, b in F)
    assert {q[a] for a in s} == set(range(9))
    assert len(w) == len(w0) == v + 1 and set(w) == set(w0) == set(range(9))
    assert all(w[a] != w[b] for a, b in E)
    assert w0[x] == w0[y] and all(w0[a] != w0[b] for a, b in E - {(x, y)})
    print(f'{v+1}/{len(E)}; actual nine-star; a lost old word and both required extending words checked')
