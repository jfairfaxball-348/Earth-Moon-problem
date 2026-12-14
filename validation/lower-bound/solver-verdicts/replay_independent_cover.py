"""Verify finite rainbow-set covers for geometry-free independent receiver gates."""
from pathlib import Path
import argparse
import json
import subprocess
import tempfile

DIR=Path(__file__).resolve().parent

def edges(d):
    n=d["n"]; E={tuple(z)for z in d["edges"]}
    assert len(E)==len(d["edges"]) and all(0<=u<v<n for u,v in E)
    return E

def packet(base):
    n=base["n"];E=edges(base);W=base["words"]
    assert 1<=len(W)<=63 and all(len(w)==n and set(w)==set(range(9))
          and all(w[u]!=w[v]for u,v in E)for w in W)
    r=(6*n-12-len(E))//3
    assert 0<=r<=12 and base["stars"]==r
    return f"{n} {len(W)} {r}\n"+"".join(" ".join(map(str,w))+"\n"for w in W)

def scope(base,d):
    n=base["n"];B=edges(base);E=edges(d)
    if d["n"]<=n or B!={z for z in E if z[1]<n} or any(u>=n for u,v in E):
        return None
    deg=[0]*d["n"]
    for u,v in E:deg[v]+=1
    if any(x>9 for x in deg[n:]):return None
    return sum(x==9 for x in deg[n:])

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--target",type=Path)
    arg=p.parse_args(); target=json.loads(arg.target.read_text())if arg.target else None
    B=json.loads((DIR/"independent-cover-words.json").read_text())
    with tempfile.TemporaryDirectory()as t:
        ex=Path(t)/"cover"
        subprocess.run(["g++","-std=c++20","-O3",str(DIR/"replay-star-cover.cpp"),"-o",str(ex)],check=True)
        for b in B:
            r=scope(b,target)if target else None
            if target and r is None:continue
            inp=packet(b)
            if target and r>b["stars"]:
                print("EULER_EXCLUDED_AFTER_DELETING_LOW_DEGREE_RECEIVERS")
                return
            out=subprocess.run([str(ex)],input=inp,text=True,capture_output=True,check=True).stdout
            assert len(out.splitlines())==2 and out.splitlines()[1].startswith("NO COVER calls "),out
            print(f"{b['n']}/{len(b['edges'])}: {b['stars']} arbitrary supports, {len(b['words'])} proper words")
            print(out,end="")
            if target:
                print("NINE_COLOURABLE_THEOREM")
                return
        if target:print("OUT-OF-SCOPE")

if __name__=="__main__":main()
