"""Decode the literal palette evidence into the independent C++ checker input."""
import gzip,json,sys
from pathlib import Path
def main():
    x=json.loads(gzip.decompress(Path(sys.argv[1]).read_bytes()))
    if len(sys.argv)>2:
        q=json.loads(gzip.decompress(Path(sys.argv[2]).read_bytes()))['root']
        assert x['n']==q['n'] and sorted(x['root_edges'])==sorted(q['edges_part1']+q['edges_part2'])
    print(x['n'],len(x['root_edges']),len(x['palette_deck']))
    for e in x['root_edges']:print(*e)
    for p in x['palette_deck']:print(*p)
if __name__=='__main__':main()
