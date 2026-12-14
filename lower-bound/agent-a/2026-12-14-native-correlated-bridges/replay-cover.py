"""Positive nonedge-equality covers; replays the structural gate hypotheses."""
from pathlib import Path
from itertools import combinations
import json

def read(s):
    return json.loads(Path(__file__).with_name(s).read_text())

def main():
    B=[d['base'] for d in read('native-bridges.json')]
    W=read('whole-coverage.json')
    assert len(B)==len(W)==2
    for d,W,goal in zip(B,W,(407,412)):
        n=d['n'];E=set(map(tuple,d['edges']))
        missing=set(combinations(range(n),2))-E
        assert len(missing)==goal
        cover=set()
        for w in W:
            assert len(w)==n and set(w)==set(range(9)) and all(w[a]!=w[b]for a,b in E)
            cover.update((a,b)for a,b in missing if w[a]==w[b])
        assert cover==missing
        print(f'{n}/{len(E)}: {len(W)} proper words cover all {len(cover)} nonedges')

if __name__=='__main__':main()
