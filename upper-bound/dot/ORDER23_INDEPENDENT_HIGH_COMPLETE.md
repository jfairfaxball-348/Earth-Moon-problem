# Order23 E87/88 unique K7: independent high exterior completely excluded

29 Dec 2026, 12:10 UTC. **Restricted finite/analytic elimination, two independent exact palette enumerations.** Completes the residual K6-block exception in UNIQUE_K7_INDEPENDENT_HIGH. No claim for high exterior with edges or universal 11.

Let C be the unique K7 of target F, |F|=23, e=87 or 88. Let h_C∈{6,7} and let B be the degree-eight exterior vertices, L the degree-seven exterior. Assume B is independent. Write b=|B|, l=|L|=16−b, c_B,c_L total incidences to C. c_B+c_L=7+h_C. Standard earlier lemmas give each palette colour forbidden on <=2 exterior vertices, each exterior vertex forbids <=5, at most one forbids5. Then 8b=e(B,L)+c_B and 7l=2e(L)+e(B,L)+c_L, hence
    2e(L)=15l−128−(7+h_C)+2c_B.
For (E,h_C)=(87,6),(87,7),(88,6),(88,7), l=9,10,7,8 respectively. The highest possible e(L) values are 10,18,−5,3. Thus K6 block impossible except (87,7), b6,l10, e(L)=4+c_B; K6 forces c_B>=11 and c_L<=3. The previous independent-high lemma handles common B available colour and absence of K6 block; assume neither condition.

## Bad component must be a single K6

Choose an admissible pair {p,q} of palette colours (each B vertex allows at least one of the two). Such a pair exists by the previous lemma, also independently checked below. Colour independent B with these colours. L lists have sizes at least degree in L. By the Gallai exact-list characterization, any uncolourable component has all lists exact and each leaf block's non-articulation vertices have a uniform leaf palette. K4/K5 or odd cycle leaf impossible: would share a C-forbidden colour among >=3 vertices. K2 or K3 end block costs at least4 or6 C-incidences, respectively, exceeding c_L<=3. There is at most one K6 block in l10 (two would have union at least11), and a component with >=2 blocks needs >=2 end blocks. Single K2/K3/odd-cycle/K4/K5 likewise impossible; a singleton has at least 7−3−2=2 available colours. Thus bad component only a single K6, call V, with all six lists equal to a five-colour set. Its two missing colours must be p,q: any other missing colour would be forbidden by C at all six, impossible. For each v∈V, d_B(v)+c_v=2.

## Exact palette lemma for six B rows

Represent each of seven colours by the nonempty set S_i⊆B of vertices forbidding it, |S_i|<=2. Colour labels permutable; sort these seven sets. Sum c_B=11..14, row weights <=5, at most one5. Admissible pairs are pairs of disjoint S_i. A colour is usable if it belongs to any admissible pair. Call a pair x,y of distinct B vertices good if they share a usable available colour. For any good pair, one can choose an admissible pair containing that shared colour and assign both vertices it, then choose an allowed colour at each other B vertex. A mandatory colour belongs to every admissible pair.

Two independent transparent C++ enumerations prove:
1. Every profile has an admissible pair and a row x of weight <=3 such that every pair x,y is good.
2. No single-occurrence colour is mandatory when c_B=11 or12. For c_B=13 there are 600 profiles with mandatory single-occurrence colour r (exactly one column has size1); each has a row x with all pairs good, and either weight <=2, or weight<=3 and r available at x.
3. All profile counts agree exactly. At c_B=14 no single-occurrence colour exists.

Primary [u23indk6.cpp](u23indk6.cpp) enumerates nondecreasing seven masks from the 21 nonempty subsets of size<=2 of six labelled vertices, checks bad-pair isolation and optional six-edge capacity enumeration. Independent [u23indk6alt.cpp](u23indk6alt.cpp) constructs each of six rows by choosing a suffix within equal-column-prefix classes and sorting new signatures: this gives each possible column multiset once, independently constructs admissible-pair matrix and good pairs. Both compile g++ -O3 -std=c++17 and run in seconds.

| c_B | profiles | no good universal row | mandatory singleton profiles |
|---|---:|---:|---:|
| 11 | 166560 | 0 | 0 |
| 12 | 234207 | 0 | 0 |
| 13 | 214410 | 0 | 600 (all satisfy special row test) |
| 14 | 98910 | 0 | 0 |
| total | 714087 | 0 | 600 |

No admissible-pair failure; no special-row failure.

## Finish the K6

If V has any C-incidence colour r that is not mandatory, choose an admissible pair avoiding r. V cannot have its common missing pair equal to the chosen pair, contradicting badness. If V has no C incidence, take row x from result 1. Since x has ≥5 L neighbours and there are only four L vertices outside V, x sees v∈V. Vertex v has two B neighbours x,y. Choose a shared usable colour and assign both it; v has strict degree-list slack and V extends.

Otherwise every C-incidence colour in V is mandatory. Since every colour already occurs on B and has at most two exterior occurrences, such a colour must be a singleton column with capacity one. Result 2 leaves only c_B=13, c_L=1 and a lone incident r. Select its special row x. If w_x<=2, x sees at least two V vertices and at least one has c_v=0, so use its neighbour pair as above. If w_x=3 and r available, x sees at least one V vertex; if it has c_v=0 use a good pair, otherwise its external neighbours are x and the unique C vertex of colour r. Choose any admissible pair (all contain r), assign x colour r, giving strict slack by duplicated exterior colour. In all cases V extends. There is no possible bad component.

**Consequences:** all four target profiles with independent B are impossible. The sole remaining carrier12 order23 profile now requires a unique K7 with at least one edge among high exterior vertices. No exclusion of e_B>=1 or other order23 edge counts. External mathematical review still needed; current universal bound 12.
