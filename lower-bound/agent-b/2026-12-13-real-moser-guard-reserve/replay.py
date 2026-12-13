"""Verify a real restorable guard spoke and genuine three-site quiet-host mounts."""
from pathlib import Path
import json
from gzip import decompress
from base64 import b85decode
from readercheck import e,word,reader,check
from rotcheck import planar_rotation
P=Path(__file__).resolve().parent
def reserved(d):
 s=d['source'];n,A=reader(s);B,E=check(d);p=tuple(d['held'])
 assert B==n==14 and p==e(*s['copy']) and p not in A and E==A|{p}and len(E)==70
 w=d['word9'];word(w,n,E,9);a,b=s['inlet'];assert w[a]!=w[b]
 w0=s['word_equal'];word(w0,n,A,9);assert w0[a]==w0[b]and w0[p[0]]==w0[p[1]]
 # Restoring the edge produces full K5+Moser on the old 12 sites,
 # so the explicit nine-word is optimal. Inlets cannot now agree:
 # by the reader proof that would force equality across the held edge.
 assert e(*s['copy']) in E
 return E
def mount(d,gate,E):
 Z=d['source'];H=Z['host'];m=H['n'];N=d['n'];a,b,g=Z['seat']
 J={int(u):v for u,v in Z['map'].items()};assert J[12]==a and J[13]==b and J[2]==g
 assert len(J)==len(set(J.values()))==14 and set(J.values())&set(range(m))=={a,b,g}and N==m+11
 assert set(H['inlet'])=={a,b}
 H0=set(map(tuple,H['edges']));L=e(J[0],J[2]);assert L==tuple(d['held'])and L not in H0
 Q=[set(map(tuple,p))for p in d['pages']];B=set.union(*Q)
 assert not Q[0]&Q[1] and H0|{e(J[u],J[v])for u,v in E}==B==set(map(tuple,d['edges']))
 for P0,R in zip(Q,d['rot']):planar_rotation(N,P0,R)
 # The original host is genuinely oppositely quiet at this interface.
 R=[set(map(tuple,p))for p in Z['host_pages']]
 assert R[0]|R[1]==H0 and not R[0]&R[1]
 assert all(all(v not in f for f in p)for v,p in zip((a,b),R))
 w0=Z['word_equal'];word(w0,N,B-{L},9);assert w0[a]==w0[b]and w0[L[0]]==w0[L[1]]
 w=d['word9'];word(w,N,B,9);assert w[a]!=w[b]
 print('Actual guarded host mount',N,len(B),'held',L,'complete exact-nine control')
if __name__=='__main__':
 d=json.loads((P/'reserve.json').read_text());E=reserved(d);print('14/70 exact nine with genuinely held edge',d['held'])
 W=json.loads(decompress(b85decode(''.join((P/'welds.b85').read_text().split()))))
 for a in W:mount(a,d,E)
