# Eight common high candidates: three disjoint missing pairs are impossible with a universal candidate

30 Dec 2026. Same arbitrary-order common deletion setup, M size8 including universal v, L=degree7(J), no K8. Q=complement M, isolate v. This excludes matching number3 in Q, without restricting board total size. Builds on local degree-list/pair-switch lemmas in BOARD_SIX_NEW_HIGH_CANDIDATES_FORBIDDEN, BOARD_SEVEN_UNIVERSAL_HIGH_NONCLIQUE_FORBIDDEN.

Take any matching of THREE missing pairs (on six of the seven non-v sites). Color pairs identically within, distinct across groups (lists>=3). Two singleton sites are v and w, distinct labels (lists>=5). Five groups total. v cap ONE contact to L (d_M(v)=7). Bad component C min internal degree>=2 (degree<=1 would see>=6 sites in<=5 colors, surplus). A private leaf set of size>=2 or single block >=3 cannot see v: singleton v would have to be FULL by canonical bad-list tests, but its cap1. Thus relevant private sets must use at most FOUR non-v groups. Single clique requires size>=4, leaf clique t>=3, long odd cycle (leaf or single) needs5 exterior colors, impossible. All-full exclusions force partial pair, so single K4 only and leaves t3/4.

## 1. No multiblock failure with three pairs

A t4 leaf needs3 exterior groups, has at least one partial pair (all-full impossible). Its partial pair consists of two double sites, both exhaust allowed2 C contacts. This pair gives no contact on any other leaf. Therefore another t3 leaf requiring4 groups cannot coexist.

If both leaves t4, each has at least one double partial pair and can OMIT only one of four non-v groups. Thus each has exactly one partial pair (two partial groups would force other leaf omit2). These partial groups differ and each is omitted on other leaf. The remaining two non-v groups must be full on BOTH leaves; a full site would see8 C-private vertices plus v (adjacent all M), exceeding degree8. Contradiction.

If both leaves t3, each needs all4 groups. Any partial pair on one leaf has a double site z plus singleton-contact site p. z exhausted all2 contacts, and p partial has total C contacts<=2, already1 on first leaf. Their group cannot cover other leaf's three private vertices, but all4 groups needed. Contradiction. Thus only single K4 components can ever fail under a size3 matching.

## 2. At most two relevant K4 components

For a K4 to fail under some matching, four non-v groups used; each site M touching C is full (4 contacts) or partial double (2 contacts) as pairs cover four, singleton w full, v unused. Hence contacts of every site to each relevant C are even (0,2,4). Every non-v site has one M neighbor v, hence total available L contacts<=7, so summed over relevant K4s even <=6 at each of seven non-v sites. v has none. Total <=42. Each such K4 costs16, so at most TWO relevant components (three would cost48). This parity bound overrides crude total contact budget50.

Each failing K4 needs at least one partial pair (all-full excluded). Given a failing matching, choose fixed partial double z of that C, replace its pair zp by zw, where w is unmatched non-v singleton full on C. z misses w by double/full lemma; p becomes singleton. New matching size3 has repeat on C, so C extends. Images injective across failing matchings: locate pair with fixed z, retain other two pairs; among fixed partial sites of C, original partner p is the singleton (or equivalently only unaccounted partial). Thus each C fails at most HALF of matchings. If only one relevant component, some matching works.

## 3. Two K4 components: escape from equal-half barrier

Suppose every size3 matching fails at least one of C1,C2. Since each failure set size<=half, they must be disjoint and cover all matchings.

Take matching failing C1. For ANY partial pair zp of C1, both z and p miss unmatched full singleton w. Swap either with w, yielding size3 matching good for C1; the new singleton is respectively p or z. Both new matchings must fail C2, so BOTH endpoints z,p of EVERY partial pair of C1 are full sites of C2 (singleton must full because all four groups used; v unused).

A failing C2 has at least one partial pair, hence <=3 full sites. Therefore C1 cannot have >=2 partial pairs (four partial endpoints would all full C2). It has exactly ONE partial pair zp. Original matching consists of zp, two pairs each with one full and one site absent from C1, and unmatched full w (three full sites total).

Switch zp to zw, unmatched p. New matching fails C2. In it z and p are full C2 as above, so pair zw full/absent for C2 and singleton p full. At least one C2 partial pair must therefore be one of the two UNCHANGED original pairs; each such pair contains one vertex absent from C1. Switch this C2 partial pair using unmatched full p (double/full nonedge exists), choosing orientation that leaves its C1-absent endpoint unmatched. New matching good C2, but cannot fail C1 because unmatched singleton absent from C1. Contradiction to covering all matchings.

Thus any size3 matching existence yields some matching repairing all low components. For no-old-overload common set m8, Q matching number<=2. No assumption about board/witness order or old overload count. Cases Q matching<=2 and m9 nonclique remain. Universal upper bound stays12.
