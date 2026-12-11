from pathlib import Path
import itertools as it
import json
from rotation_replay import edge,verify_pages

def clique(A):return set(it.combinations(sorted(A),2))
def es(A):return {edge(*p)for p in A}
def word(n,w,E):
    assert len(w)==n and set(w)<=set(range(9)) and all(w[a]!=w[b]for a,b in E)
def dproof(s):
    E=es(s['base_pages'][0])|es(s['base_pages'][1]);V=set(range(11))
    def compact(E):
        U=clique(range(11))-E
        X={u for p in U for u in p}
        assert len(X)==len(U)==5 and all(sum(x in p for p in U)==2 for x in X)
    compact(E)
    for a in s['steps']:
        L=es(a['local_pages'][0])|es(a['local_pages'][1]);k=a['local_order'];q,r=a['local_gap'];u=tuple(a['old_edge'])
        assert u in E and edge(q,r)not in L
        if k==9:assert L|{edge(q,r)}==clique(range(9))
        else:assert k==11;compact(L|{edge(q,r)})
        M=dict(a['new_map']);S=set(M.values());v,=V&S
        assert len(M)==len(S)==k and v in u and v in (M[q],M[r])
        x,=set(u)-{v};y,={M[q],M[r]}-{v};g=edge(x,y)
        assert g==tuple(a['bridge'])
        E=(E-{u})|{edge(M[i],M[j])for i,j in L}|{g};V|=S
    # An eight-colouring of either edge-deleted summand would equate
    # the deleted endpoints. The new bridge contradicts both equalities.
    assert len(V)==29 and len(E)==134 and E==es(s['edges_part1'])|es(s['edges_part2'])
    word(29,s['colouring9'],E);return E
def main():
    data=json.loads(Path(__file__).with_name('certificate.json').read_text());B=dproof(data['source'])
    for d in data['graphs']:
        n=d['n'];N=d['core_n'];H=verify_pages(d);r=tuple(d['reserve']);s=d['rank9_before'];w=d['word9']
        assert n==66 and N==12 and r in H
        word(n,w,H);word(n,s,H-{r});assert s[r[0]]==s[r[1]]
        P=[es(p)for p in d['core_pages']];E=set.union(*P)
        assert not P[0]&P[1] and E=={g for g in H if max(g)<N}
        V=set(range(N));L=E.copy();Hsh=[es(p)for p in d['pages']]
        for p in d['grafts']:
            f={int(u):v for u,v in p['map'].items()};a,b=p['seam'];x,y=p['port'];s=p['owner']
            assert f[a]==x and f[b]==y and edge(a,b)in B and edge(x,y)in P[s]
            assert set(f)==set(range(29)) and len(set(f.values()))==29 and set(f.values())&V=={x,y}
            A={edge(f[u],f[v])for u,v in B}
            assert not any(x in g for g in (A&Hsh[1-s])) or not any(y in g for g in (A&Hsh[1-s]))
            L|=A;V|=set(f.values())
        assert V==set(range(n)) and L==H
        A=set(d['rim']);Q=set(d['bank'])
        assert len(A)==5 and len(Q)==4 and not A&Q
        if 'reference_triangle'in d:
            T=set(d['reference_triangle'])
            assert len(T)==3 and len(A|Q|T)==N and r in clique(T)
            assert E==clique(A)|clique(Q)|clique(T)|{edge(u,t)for u,t in it.product(A|Q,T)}|es(d['forbidden_named'])
            assert len({w[u]for u in A}&{w[u]for u in Q})>=3
            print('lean typed transmitter',n,len(H),'forces three distinct bank hits')
        else:
            t=d['old_cap'];U=set(r);g=tuple(d['opened_contact']);assert len(U)==2 and len(A|Q|{t}|U)==N
            P0=clique(A)|clique(Q)|{edge(u,v)for u,v in it.product({0,1},Q)}|{edge(t,v)for v in A|Q}
            assert g in P0 and g not in E
            if d['gate_kind']=='cap':assert t in g and set(g)-{t}<=Q
            else:assert set(g)<=Q
            assert E==(P0-{g})|{edge(u,v)for u,v in it.product(U,A|Q|{t})}|{r}
            q=d['word_two_hits'];word(n,q,H)
            assert len({q[u]for u in A}&{q[u]for u in Q})==2 and q[g[0]]==q[g[1]]
            # Unless the opened endpoints agree, the old nine labels
            # still occupy 9-h hues, with t adding a distinct hue.
            # Two actual adjacent universal readers then require h>=3.
            print('transport alternative',n,len(H),d['gate_kind'],g,'both branches have explicit ordinary nine-words')
if __name__=='__main__':main()
