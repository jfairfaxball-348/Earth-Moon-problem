"""Check coverage of the independent proof-replay ledger."""
import argparse,gzip,hashlib,json,re,subprocess,sys
from pathlib import Path
D=Path(__file__).resolve().parent
PREV=D.parent/'2026-12-06-trim-geometry-closure'
def main():
 p=argparse.ArgumentParser();p.add_argument('--deck',type=Path);p.add_argument('--drat-trim',type=Path);a=p.parse_args()
 A=json.loads((D/'audit.json').read_text());c=(D/'proof-replay.json.gz').read_bytes()
 assert hashlib.sha256(c).hexdigest()==A['compressed_manifest_sha256']
 H=json.loads(gzip.decompress((PREV/'residual.json.gz').read_bytes()))
 X=json.loads(gzip.decompress(c));assert len(X)==len(H)==A['externally_verified']==2681
 V={q['case'] for q in H};W=set()
 for w in X:
    assert w['case'] in V and w['case'] not in W
    assert w['rounds']==0 and w['state']=='VERIFIED'
    assert all(re.fullmatch(r'[0-9a-f]{64}',w[k]) for k in ('cnf_sha256','proof_sha256'))
    W.add(w['case'])
 assert W==V
 assert hashlib.sha256(json.dumps(X,sort_keys=True,separators=(',',':')).encode()).hexdigest()==A['proof_fingerprint_manifest_sha256']
 print('Manifest covers exactly all 2,681 residual scopes.')
 if a.deck or a.drat_trim:
    assert a.deck and a.drat_trim
    subprocess.run([sys.executable,str(PREV/'verify.py'),str(a.deck),'--replay','drat-all','--drat-trim',str(a.drat_trim)],check=True)
if __name__=='__main__':main()
