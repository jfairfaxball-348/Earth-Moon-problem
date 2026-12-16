from pathlib import Path
import json,sys
from shortfaces import build,test,realize_rotation
p=Path(__file__).with_name('face-fixtures.json')
for d in json.loads(p.read_text()):
    n=d['n'];P=set(map(tuple,d['edges']))
    m=build(n,P,set(),0)
    F=test(m,P,d['rot'])
    assert len(P)==d['m'] and sorted(map(len,F))==d['profiles']
    realize_rotation(n,P,F)
    print(d['label'],len(P),[v for v in d['profiles']if v!=3])
