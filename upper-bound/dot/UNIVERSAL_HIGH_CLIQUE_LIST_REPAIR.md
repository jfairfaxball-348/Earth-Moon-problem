# Local list repair for high cliques with many common low neighbors

30 Dec 2026. **Unconditional arbitrary-order reducibility** from actual outside coloring, no BK and no no-low-K8. Novel complement to private K4 helper batch and main repo Proposition1: many common low neighbors can rule out a clique inside a counterexample with entirely arbitrary OTHER high graph. The patch has bounded size for the stated degree hypotheses, as forced by those hypotheses, not a bounded search of graph order.

## 1. Palette compression with list slack

Let U be any graph on n vertices, every L(x) subset of the same k-color palette and |L(x)|>=d_U(x)+a, a>=1. Fix a set A of free labels (possibly empty). Proper L-coloring exists greedily. Among them minimize m=#used labels outside A. At least 2m−n of these charged labels occur exactly once (since each other charged label uses >=2 vertices; free-colored vertices only increase the singleton bound).

For any singleton charged label at x, every available color in A or another already-used charged label must occur on a neighbor of x. Otherwise recolor x and remove its singleton charged label, lowering m. Hence |L(x)∩(A∪used charged)|<=d_U(x)+1, and x has at least a−1 available labels in the globally unused charged palette (size k−|A|−m).

If there are two nonadjacent singleton charged vertices with a common available unused charged label, recolor both simultaneously to it. Their two old singleton labels vanish, one new charged label appears, and properness holds since new label unused globally and the two nonadjacent. Contradiction. In particular an optimum with

    2m−n > omega(U),  and  k−|A|−m < 2(a−1)

is impossible (if unused palette <a−1, even one singleton suffices). This elementary compression lemma is independent of graph size.

## 2. Set up actual clique deletion

Let G be a minimum-order biplanar non-11-colorable graph. No K9. Let B be a clique of t>=4 vertices of original degree<=D. Let U be u common neighbors of B, all of original degree<=12. Delete B∪U and 11-color the proper remainder by minimality (empty remainder fine). Each x∈U has t neighbors B, so its actual available list from fixed outside satisfies

    |L_U(x)| >= 11−(12−t−d_U(x)) = d_U(x)+t−1.

Also omega(U)<=8−t since U completely joined to B. For each b∈B let F_b be the colors already used on its neighbors outside B∪U. Clearly |F_b|<=D−(t−1)−u.

If one can color U so that each b has a list from [11]−(colors(U)∪F_b) with an SDR, then color B and extend entire G. No external degree or cardinality assumption. F_b are actual fixed color sets; no reconstruction or independence assumption.

## 3. Unconditional true-neighborhood clique exclusion at degree<=14

Suppose D<=14 and all vertices of B have NO exterior neighbors other than U, i.e. F_b=empty necessarily (U may touch other highs). Then u<=15−t. Use lemma a=t−1, k=11, A empty. If m>=12−t (too many to extend B), then
- number of singleton charged vertices >=2(12−t)−u >=9−t > omega(U) (<=8−t),
- unused palette <=t−1 <2(t−2) for t>=4.
Impossible. Thus U can be colored using <=11−t labels, leaving t common labels to color B. **No clique of >=4 mutually adjacent vertices of degree<=14 with identical exterior low neighborhood exists in a minimum Earth–Moon counterexample.** This excludes all-high K4 with ten universal low neighbors at degree13, regardless of arbitrarily many other high vertices elsewhere.

## 4. Stronger: one exterior exception per clique member at degree<=13

Suppose D<=13 and every b has at most ONE outside-B neighbor not in U, i.e. u>=d_G(b)−t for all b (each F_b size<=1). If u<=13−t (for all degree13 members equality in one-exception case), use the following. First lemma A empty shows m<=11−t, since for m>=12−t singleton bound >=11−t > omega(U), unused <=t−1. Let C be the >=t labels unused on U.

If |C|>=t+1, every b has >=t available; Hall. If |C|=t, each b has >=t−1 available, hence Hall fails only if all t lists coincide in one (t−1)-set. Equivalently all F_b equal the same singleton {c}⊂C. If F_b are not all equal nonempty singletons, this case impossible and done.

If all F_b={c}, instead color U with c as FREE label, A={c}. If m (charged colors used besides c)>=11−t, singleton bound >=2(11−t)−u >=9−t > omega(U), unused CHARGED labels <=10−(11−t)=t−1<2(t−2). Impossible. Thus <=10−t charged labels used, so at least t of the 10 labels other than c remain available for every b, and color B.

If u>13−t, given D<=13, necessarily u=14−t and no exterior neighbors, already §3. If u smaller the same proof still works provided at most one actual outside neighbor per b. This proves the full statement without assuming all b exactly degree13.

**In particular a K4 of degree13 vertices with at least NINE common low neighbors is reducible, regardless of arbitrarily many other high vertices in G and arbitrary partial/exterior adjacencies.** True twin case 10 and one-exception case9 both eliminated. If degree13 K4 is saturated in previous orbit framework, it can have at most8 universal low neighbors in the entire G, before considering residual-critical support.

## 5. Where this helps / gap

PRIVATE_K4_BATCH_SEED_REPAIR removes all isolated high K4 components with >=6 private nonuniversal low helper candidates simultaneously; the present local list repair independently removes any degree13 K4 with >=9 common low neighbors, no restriction on other high graph. If H consists of isolated K4 and K4-free components and contacts all private, a surviving obstruction must have a K4 with <=5 private nonuniversal helpers and <=8 universal lows. Since its outside incidence40, each partial helper contributes<=3, universal4, this forces u>=7 (at u<=6 total<=24+15=39). So all-private unresolved local cases concentrate in u=7 or8 with 2–3 exceptions per high. This is a mathematically forced bounded **local** interface within an all-order reduction, not a bound on G's order. For u=8 each high has two outside exceptions; Hall on four lists still easy to state, but palette compression above doesn't yet force compatible choices for arbitrary F_b. Do not assume universal local list repair for those regimes without proof. Shared contacts and high clique components with extra high neighbors also remain.

Universal bound remains12. These lemmas are unconditional and actual extension arguments in a minimum counterexample (not just sufficient seed conditions).
