# Operation Critical Core Fusion II — donor page mobility (8 December 2026)

Owner-invoked temporary Agent C bounded experiment. Input: owner-supplied critical-core-fusion.zip, Board B (Agent A native_core37_packet_dec8_1740.gz reconstruction from Critical Core Fusion I). This is a fixed finite domain exclusion, not a 10-chromatic witness. Both 37/197 donors share the triangle on 19,21,22; the invariant 71/391 donor union has minimum degree 9. No donor edge or vertex identity was deleted. The strict arm kept all five original cross contacts; the relaxed arm replaced them with private-to-private contacts.

## Results

- Exhausted 391 single donor-edge transfers: 39 preserve the full 71/396 Board B; 53 preserve the cross-free donor backbone. Exhausted 195*196 reciprocal donor swaps on the cross-free pages: 751 feasible.
- Exact private-contact eligibility (1156 pairs per page) computed with Boost Boyer-Myrvold on 102 distinct assignments (baseline, all 53 single moves, 48 sampled swap/walk assignments). Maximum page-labelled envelope 44 versus baseline 37.
- 175 distinct greedy page-pair outcomes, all checked nine-colourable; 66 strict, 109 relaxed. Strict maximum 397 edges; relaxed maximum 398. All have full 71-vertex nine-core.
- Exact feasible-subset enumeration on each page, inclusion-maximal filtering, then Cartesian products gave 14,626 maximal pairs (1,830 distinct contact unions), all nine-colourable. Max size 398 on 19 assignments. Frozen normalized pool of 1,155 proper words: strongest exact case kills 940, retains 215.
- Three fixed proper nine-words collectively cover ALL 1,830 unions (successive new coverage 1560,256,14). The minimum cover size was not proved. NetworkX independently checked all 102 backbone partitions, all 175 augmentation page pairs, all 14,626 saved maximal-pair words and all 1,706 eligible page-labelled contact triples that would kill all three words. None of the triples coexist in planar pages. This proves that every private-contact augmentation of each tested partition retains at least one of these words, given the exact Boost eligibility census. The optional full independent NetworkX contact census was not run. No fresh proof of donor rank-nine lower bounds; inherited unchanged from input. No claim about untested page assignments, internal contacts, or contacts incident on shared vertices.

## Best explicit board

Zero-based pages. Starting from Board B below, remove the five cross contacts X, transfer (19,59) to page 0 and (21,48) to page 1; add page 0 contacts (25,48),(25,60),(23,48),(23,49),(23,51),(20,60), and page 1 contact (11,48). The first cover word below is a proper nine-colouring. This gives 71/398. The original rank-nine donor union is unchanged.

## Compact literal replay input

Each edge is encoded as 71*u+v (u<v); each move is encoded as 5041*destination_page+71*u+v. Semicolons delimit the 102 assignments relative to the original backbone; the initial empty field is baseline. Each move in a field changes a different edge from its original page. The following standalone replay independently recomputes only the individual eligible edges that can kill at least one of the three cover words, and tests every possible triple. It does not rely on saved greedy or maximal-set counts. It is a transcription of the executed verifier plus the full eligibility step; this compact standalone transcription has not been separately executed here.

```python
import itertools as I
import networkx as nx
from functools import lru_cache
N=71
P0="12,14,16,22,73,75,76,77,79,81,86,89,107,145,147,148,151,152,160,178,218,220,222,289,290,292,361,362,363,433,435,436,506,746,793,794,803,805,807,866,867,868,869,870,874,875,876,947,949,1009,1010,1011,1016,1082,1083,1101,1153,1225,1237,1239,1243,1307,1310,1314,1370,1405,1406,1407,1409,1410,1441,1443,1444,1445,1447,1514,1515,1517,1518,1528,1539,1540,1542,1548,1551,1585,1588,1657,1658,1684,1730,1731,1895,1897,1903,2017,2019,2020,2021,2023,2091,2092,2095,2162,2164,2166,2233,2234,2236,2305,2306,2377,2450,2676,2678,2680,2737,2739,2740,2741,2743,2745,2750,2753,2768,2811,2812,2815,2816,2824,2839,2882,2884,2886,2953,2954,2956,3025,3026,3027,3097,3099,3100,3170,3407,3457,3458,3466,3468,3530,3531,3533,3534,3536,3537,3608,3610,3673,3674,3675,3746,3747,3762,3817,3889,3898,3900,3904,3968,3971,3975,4033,4034,4035,4037,4105,4106,4178,4179,4465,4467,4468,4469,4471,4539,4540,4543,4610,4612,4614,4681,4682,4684,4753,4754,4755,4825,4827,4898"
P1="1,3,4,5,6,7,8,9,10,11,13,15,17,28,30,31,32,33,34,35,36,78,146,149,150,217,219,221,226,230,291,301,364,365,383,434,505,507,577,578,649,667,670,673,795,796,797,798,799,800,801,802,806,808,840,865,937,938,939,940,941,1012,1081,1085,1154,1155,1156,1163,1369,1371,1372,1373,1374,1375,1376,1397,1408,1513,1516,1549,1550,1586,1587,1610,1615,1618,1619,1620,1621,1622,1623,1659,1660,1729,1801,1802,1873,2022,2089,2090,2093,2094,2161,2163,2165,2235,2307,2308,2378,2379,2449,2521,2665,2667,2668,2669,2670,2671,2672,2673,2674,2675,2677,2679,2681,2689,2691,2692,2693,2694,2695,2696,2697,2742,2809,2810,2813,2814,2881,2883,2885,2890,2894,2955,2965,3028,3029,3044,3098,3169,3171,3241,3242,3313,3328,3331,3334,3459,3460,3461,3462,3463,3464,3467,3469,3529,3532,3601,3602,3603,3604,3605,3676,3745,3748,3818,3819,3824,4107,4108,4177,4249,4250,4321,4470,4537,4538,4541,4542,4609,4611,4613,4683,4756,4826,4897,4969"
X={(11,59),(23,51),(26,49),(26,51),(26,57)}
MOVES=";5053;5116;5122;5186;5333;5834;5835;5907;5908;5909;5910;5911;6052;6411;7780;7786;8499;8572;8575;8716;9794;9795;9796;9868;9939;11;795;1369;1371;1372;1373;1374;1375;1376;1408;1513;1516;1610;1619;1622;1659;1729;2093;2307;2378;2379;2675;2681;2809;3028;3459;3532;4177;1408,5835;1408,7780;1610,6446;1610,9868;1408,7786;1408,5911;1610,9796;1408,5834;1610,9794;1610,5186;2093,5835;3459,6411;1610,9939;1610,6052;4177,6411;1516,6411;1610,8499;1408,8572;1610,7780;2809,5835;1376,9868;2809,7997;2093,9796;2093,8572;1373,5122;1374,5122;2093,9795;434,5116;1619,5116;2809,5909;4177,5907;1516,5122;2809,5835,9939;2809,5835,8716,9939;1408,7786,9868;795,1408,7786;1408,2681;1513,8572;2809,5835,5907;1408,2379;3028,4177;795,2093,5835;1513,2093,5835;1408,6580;1513,2093,2307,5835;1610,2809,5835,9939;1369,5835;5835,9794"
W=["50248637184023718646253047214043762183257618402786075421184210636542018","68231047583124758036254130243631702548383610427576035241173810601527436","50567182306028736148753462137578362083267058410778516023160214104682571"]
P=[{divmod(int(x),71) for x in s.split(",")} for s in [P0,P1]]
assert list(map(len,P))==[199,197] and not P[0]&P[1] and X<=P[0]|P[1]
B=[p-X for p in P];E=B[0]|B[1]
def G(e):
    g=nx.Graph();g.add_nodes_from(range(N));g.add_edges_from(e);return g
def good(e,w):return all(w[u]!=w[v] for u,v in e)
assert len(E)==391 and min(dict(G(E).degree()).values())==9
assert all(len(w)==71 and set(w)==set("012345678") and good(E,w) for w in W)
C=set(I.product(set(range(37))-{19,21,22},range(37,71)))
assert not E&C and len(C)==1156
K=[{e for e in C if not good([e],w)} for w in W]
U=set.union(*K)
@lru_cache(maxsize=4096)
def planar(p):return nx.check_planarity(G(p))[0]
def ok(p):return planar(frozenset(p))
@lru_cache(maxsize=256)
def eligibility(p):return frozenset(e for e in U if ok(p|{e}))
seen=set();triples=0
for field in MOVES.split(";"):
    q=[p.copy() for p in B]
    for a in map(int,field.split(",")) if field else []:
        h,a=divmod(a,5041);e=divmod(a,71)
        q[1-h].remove(e);q[h].add(e)
    assert q[0]|q[1]==E and not q[0]&q[1] and all(ok(p) for p in q)
    seen.add(frozenset(q[0]))
    A=[eligibility(frozenset(p)) for p in q]
    opts=[[(h,e) for h in range(2) for e in A[h]&k] for k in K]
    for t in I.product(*opts):
        triples+=1
        assert not all(ok(q[h]|{e for k,e in t if k==h}) for h in range(2))
assert len(seen)==102 and triples==1706
q=[p.copy() for p in B]
for h,e in [(0,(19,59)),(1,(21,48))]:
    q[1-h].remove(e);q[h].add(e)
q[0].update({(25,48),(25,60),(23,48),(23,49),(23,51),(20,60)})
q[1].add((11,48))
assert not q[0]&q[1] and len(q[0]|q[1])==398 and all(ok(p) for p in q) and good(q[0]|q[1],W[0])
print("PASS: 102 assignments, 1706 kill triples rejected, 71/398 board checked")
```

## Next constructive operation

Use the three-word cover as a separation oracle: target coupled page changes that make one monochromatic contact from each of the three words jointly realizable. Do not optimize individual contact count. If all three are eliminated, find a fresh nine-word or obtain a checkable UNSAT proof; extend the counterexample pool. Consider changing donor architecture, in particular asymmetric smaller donor bodies, if the geometric rigidity persists. The latest A log at 20:38 UTC also contains 56/323 and 70/405 double-apex exact-ten targets with no K9 but without complete page splits; these are separate promising leads, not consequences of this experiment.

Established bounds unchanged: 9 <= chi_2 <= 12.
