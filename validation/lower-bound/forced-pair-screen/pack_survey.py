"""Pack the fixed repository snapshot's screening receipts for publication."""
from collections import Counter
import base64
from glob import glob
import gzip
import hashlib
import json
from pathlib import Path
import sys


def b64packet(src, dest):
    body=Path(src).read_bytes()
    z=base64.b64encode(gzip.compress(body,compresslevel=9,mtime=0)).decode()
    Path(dest).write_text('\n'.join(z[i:i+100]for i in range(0,len(z),100))+'\n')
    return hashlib.sha256(body).hexdigest()


def main():
    prefix=(sys.argv[1]if len(sys.argv)>1 else "final")
    fin=json.loads(Path(prefix+'_summary.json').read_text())
    A=json.loads(Path(prefix+'_selection_audit.json').read_text()) if Path(prefix+'_selection_audit.json').exists() else json.loads(Path('selected_audit.json').read_text())
    digest=b64packet(prefix+'_proofs.jsonl','snapshot-positive-proofs.jsonl.gz.b64')
    ledger=b64packet(prefix+'_ledger.jsonl','snapshot-screen-ledger.jsonl.gz.b64')
    rows=[json.loads(z)for z in Path(prefix+'_ledger.jsonl').read_text().splitlines()if z]
    certs=[json.loads(z)for z in Path(prefix+'_proofs.jsonl').read_text().splitlines()if z]
    assert len(rows)== A['selected_explicit']+A['selected_candidate_or_partial']
    assert len(rows)==sum(fin['status'].values())
    assert len(certs)==fin['status']['NOT-BIPLANAR']
    assert {r['graph_sha256']for r in certs}=={r['graph_sha256']for r in rows if r['verdict']=='NOT-BIPLANAR'}
    assert len({r['graph_sha256']for r in rows if 'graph_sha256' in r})==len(rows)-fin['status'].get('UNSCREENED',0)
    C=Counter()
    files=[]
    for p in sorted(glob('shards/audit_*.json')):
        z=json.loads(Path(p).read_text());C.update(z['counts'])
        files.append(z)
    U=dict(snapshot=files[0]['commit'],selection=A,screen=fin,
           controls_preserved=True, audited_tracked_rows=C['files_considered'],
           entire_raw_blobs_read=C['files_read'],
           per_graph_limits={'target_supports':384,'euler_cut_attempts':8},
           capped_no_certificate=dict(supports=sum(bool(r.get('support_budget_reached'))for r in rows),
               euler=sum(bool(r.get('euler_budget_reached'))for r in rows)),
           positive_rule_legs=Counter(x['kind'] for r in certs for x in r['certificate'].get('legs',[])),
           proofs_raw_sha256=digest,ledger_raw_sha256=ledger,shard_audits=files,
           compressed_edge_supplement=json.loads(Path('shards/compressed-edges-audit.json').read_text()))
    Path('SNAPSHOT_AUDIT.json').write_text(json.dumps(U,indent=2)+'\n')
    print(json.dumps({k:v for k,v in U.items()if k not in ('shard_audits',)},indent=2))

if __name__=='__main__':main()
