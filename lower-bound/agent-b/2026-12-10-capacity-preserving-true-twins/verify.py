"""Verify native closed-neighbourhood duplication, room preservation, and reserve words."""
import json
from pathlib import Path
from rotation_replay import verify_pages
from marker_replay import check

def ck(d):
 E=verify_pages(d)
 assert len(d['steps'])>=1
 old=d['n']
 for root,z,ports in reversed(d['steps']):
  assert z==old-1 and root<z and {root,z}.isdisjoint(d['marker'])
  ports=set(ports)
  def neigh(x):
   return {b if a==x else a for a,b in E if x in (a,b)}
  assert root in ports and neigh(z)==ports and neigh(root)-{z}==ports-{root}
  E={p for p in E if z not in p};old-=1
 check(dict(d,id=d['id']))
 # Removing the newborn labels gives planar layers by heredity; the checked closed
 # neighbourhood allows every admissible independent set to collapse to the root.
 print("checkable twin chain",old,"->",d['n'],"steps",d['steps'])

if __name__=="__main__":
 for d in json.loads(Path(__file__).with_name("certificate.json").read_text()):ck(d)
