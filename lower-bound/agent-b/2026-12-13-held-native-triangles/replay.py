import json,sys
from pathlib import Path
P=Path(__file__).resolve().parent
L=P.parent/'native-proxy-colour-languages'
if not L.exists():L=P.parent/'native_proxy_colour_languages_checkpoint'
sys.path.insert(0,str(L))
from controls import geom,word
def e(u,v):return tuple(sorted((u,v)))
def verify(d):
 E=geom(d);word(d,E,9)
 n=d['n'];a,b=d['held'];u=d['anchor'];F=tuple(d['held'])
 assert (a,b)==(n-2,n-1)and n-2==d['old_n']and d['held_page']in (0,1)
 assert list(F)in d['pages'][d['held_page']]
 assert {e(a,u),e(b,u),F}<=E
 for x,N in zip((a,b),d['guards']):
  assert set(N)=={j for j in range(d['old_n'])if e(j,x)in E}and u in N
 i=d['equal_word9'];word(dict(n=n,word9=i),E-{F},9);assert i[a]==i[b]
 print('Both labelled pages; equal word after deleting the actually held edge',n,len(E),d['held_page'],d['guards'])
if __name__=='__main__':
 for d in json.loads((P/'charts.json').read_text()):verify(d)
