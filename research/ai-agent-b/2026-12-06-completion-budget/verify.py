"""Replay the completion budget on two earlier exact-ten catalogues."""
import argparse,collections,gzip,hashlib,json
from pathlib import Path
from certified_separator_budget import needed

D=Path(__file__).resolve().parent
def replay():
    H=D.parent
    c=H/'2026-12-05-order32-peeled-cores'/'evidence.json.gz'
    p=H/'2026-12-05-marked-exchange-geometry'
    Q=[]
    for x in json.loads(gzip.decompress(c.read_bytes()))['cores']:
       Q.append(('peeled',x['id'],x['core']))
    for f in sorted(p.glob('part-*.json.gz')):
       for x in json.loads(gzip.decompress(f.read_bytes())):
          Q.append(('marked',x['id'],x))
    stats=collections.defaultdict(collections.Counter)
    rows=[]
    for label,uid,q in Q:
        s=stats[label];s['scanned']+=1
        E={tuple(e) for e in q['edges']};assert len(E)==len(q['edges'])
        r=needed(q['n'],E)
        if not r['separators']:continue
        s['with_disk_separator']+=1;s['proved_nonbiplanar']+=r['literal_exclusion']
        r.update(group=label,id=uid,graph_sha256=hashlib.sha256(json.dumps([q['n'],sorted(E)],separators=(',',':')).encode()).hexdigest())
        rows.append(r)
    return {'counts':stats,'details':rows}
def main():
    p=argparse.ArgumentParser()
    p.add_argument('--write',action='store_true')
    a=p.parse_args()
    X=replay()
    if a.write:(D/'audit.json').write_text(json.dumps(X,indent=2)+'\n')
    else:assert json.loads(json.dumps(X))==json.loads((D/'audit.json').read_text())
    assert X['counts']['peeled']['proved_nonbiplanar']==2
    assert X['counts']['marked']['proved_nonbiplanar']==26
    print(json.dumps(X['counts']))
if __name__=='__main__':main()
