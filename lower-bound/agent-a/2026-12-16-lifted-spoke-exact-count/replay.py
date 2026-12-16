"""Check both native additions, their independent effects, and the old-seam shape."""
import argparse,json,runpy
from pathlib import Path
from itertools import combinations
R=Path(__file__).resolve().parent
def load(x):return json.loads(x.read_text())
def run(b1511,a1510):
    T=runpy.run_path(str(a1510/'replay.py'))
    E,geo,proper=(T[z]for z in ('E','geometry','proper'))
    G=load(R/'sparse134-donor.json');core=E(G['edges'])
    assert core==T['donor']() and len(core)==134
    d=load(b1511/'rank9-double-fold-33-176.json')
    g=load(R/'rank9-lifted-33-177.json');h=load(R/'rank9-lifted-pair-33-178.json')
    for x in (d,g,h):assert x['n']==33
    P=geo(d);Q=geo(g);W=geo(h);assert list(map(len,P))==[87,89]
    A=(0,14);B=(10,12);old=P[0]|P[1]
    assert A not in old and B not in old
    assert Q==[P[0]|{A},P[1]] and W==[P[0]|{A,B},P[1]]
    assert {e for e in old if e[1]<29}==core|{(1,14),(5,16)}
    wA,wB=load(R/'lifted-ablation-words.json')
    proper(wA,33,old|{B});proper(wB,33,old|{A})
    assert wA[0]==wA[14] and wB[10]==wB[12]
    # Verify every extra old edge in the factored model is accounted for.
    blocks=[set(range(11)),{2,*range(11,19)},{12,*range(19,29)}]
    assert {e for e in core if not any(set(e)<=q for q in blocks)}=={(0,18),(11,21)}
    assert blocks[0]&blocks[1]=={2} and blocks[1]&blocks[2]=={12} and not blocks[0]&blocks[2]
    assert set(combinations([0,1,4,5,6,7,8],2))<=core
    print('VERIFIED: labelled rank-nine donor and 33/177 and 33/178 splits; each new comparison excludes a word the other allows.')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('packet1511',type=Path);p.add_argument('packet1510',type=Path);a=p.parse_args()
    run(a.packet1511,a.packet1510)
