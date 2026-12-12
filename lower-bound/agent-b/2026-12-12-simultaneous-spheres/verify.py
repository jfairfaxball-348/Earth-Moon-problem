import json
import sys
from pathlib import Path
from rotation_replay import verify_pages

def replay(receipt):
    P=verify_pages(receipt)
    E=set(map(tuple,receipt['edges']))
    assert len(E)==len(receipt['edges'])
    assert P[0]|P[1]==E
    print(f"Certified {receipt['n']}/{len(E)} into {len(P[0])}+{len(P[1])} edges")

if __name__=='__main__':
    names=(list(map(Path,sys.argv[1:])) if len(sys.argv)>1
           else sorted(Path(__file__).parent.glob('layers-*.json')))
    assert names, 'Provide saved rotation receipts'
    for name in names:
        replay(json.loads(name.read_text()))
