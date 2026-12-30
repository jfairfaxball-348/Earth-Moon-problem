# Fixed triple blockers under arbitrarily many saturated K4 choices

30 Dec 2026. Strengthens ISOLATED_K4_CORE_PEELING_BATCH. General all-order actual simultaneous contact restrictions for isolated high K4 hypotheses. No new occurrence theorem for arbitrary H.

Use same global max-weight (high 1+epsilon, low1) 3-colorable S min e(S), Δ13, H components K4-free or isolated K4. Saturated clique family B_i pairwise anticomplete, each can independently omit any one member and permute labels on other three; S0 fixed selected set outside ALL saturated B_i. A low z contacting any B_i is outside S0 (indeed outside S initially), every joint choice preserves optimum.

## 1. Fixed-label saturation across all movable cliques

**If z is not universal to ANY saturated clique, then it sees ALL THREE labels in the FIXED S0.** For any desired label c, independently choose a nonneighbor of z inside each B_i as a selected vertex carrying c (one exists because nonuniversal; choose a different member omitted). No c-neighbor among any movable clique is then possible. If z misses c in S0 it could be inserted in c, increasing weight contradiction. Thus fixed triple, not just one outside each individual clique. All arbitrary-many clique permutations really commute because H components anticomplete and no clique neighbors in S0.

If z universal to any saturated clique, it has >=3 selected high contacts already in every choice. As before shared universal contacts between two saturated cliques pay both in 8-core automatically.

## 2. Exact pressure of shared partial contacts

For z nonuniversal across all cliques, put a(z)=|N(z)∩S0|>=3. Let t_j(z)=#contacts in B_j (0..3 here). A necessary condition for z NOT immediately peeling in residual 8-core is

    sum_j [t_j(z)−1_{v_j adjacent z}] <= d_G(z)−8−a(z).

In particular for ordinary degree12 z the total selected contacts across ALL movable cliques at most1; for root degree11 it must be zero, or z already peels. If a(z)>=4 ordinary then must have zero; a(z)>=4 root peels always. Each root shared across multiple cliques can survive only if each contact consists of exactly one vertex in each touching clique and ALL those vertices are simultaneously omitted. An ordinary partial contact can survive at most one selected incidence among all cliques. This is a stronger product constraint than independent per-clique outside domination.

For uniformly independent random omissions (each four choices equiprobable), the number of selected contacts from clique j is t_j−Bernoulli(t_j/4), independent across j. Example conditional on a bad v_i adjacent z:
- if root, t_i=1 and any other t_j>=2 forces peel; if k additional singleton clique contacts, chance still unpeeled <=4^(−k);
- if ordinary, t_i>=3 forces peel, t_i=2 and k additional singleton contacts chance unpeeled <=4^(−k); any extra t_j>=2 forces peel in that case;
- if ordinary t_i=1 and two other singleton contacts, chance unpeeled <=7/16 (both selected probability9/16), one other double contact chance <=1/2; larger multiplicity decreases it.
Extra fixed S0 contacts improve all bounds. Thus many genuinely shared contacts are advantageous for core repair rather than only obstacles to adding seed helpers.

For a saturated B with no independent simple payment from prior file, all partial root contacts have multiplicity one, ordinary at most two. There are >=16 partial incidences in an isolated B (actual geometric exclusion of >=7 universal lows), hence >=8 distinct partial low neighbors. Split them into fixed-blocked nonuniversal contacts vs universal in some other saturated clique. The latter already see3 selected from that other clique. If root plus any additional selected contact, or ordinary plus two, peel. This gives exact pressure inequalities on shared incidence families.

## 3. Possible next global combinatorial step

An omission assignment is valid if every B_i's omitted vertex adjacent at least one peeled low (or becomes lower degree after full 8-core peeling). Previous file gives exact degree formula for each low. Use the fixed-triple improvement to seek Hall/LLL or bounded-dependency product argument. If for each possible omitted member there are several neighboring low contacts whose peeling events depend on disjoint sets of other cliques, the above failure probabilities multiply. A cluster's events touch only cliques incident through its <=40 external incidence tokens, each low degree<=12. Can apply variable LLL with actual dependency graph if event bounds strong enough. No assertion that every resistant B has those disjoint supports.

For simple support contacts (root with other singleton cluster, or ordinary t_i=2 with other singleton cluster), payment reduces to forbidding one omission choice at another clique, with possible alternative supports. Do not infer existence merely because each option has one support: directed one-conflict-per-option graphs can have no independent transversal (e.g. each of four options in a central part forbidden by all four options in a separate leaf part). Need actual degree/contact multiplicity/multiple alternatives or a new global exchange. This is a useful caution against another local-to-universal gap.

Overall this makes shared low contacts a precise coupled peeling problem, with labels eliminated from constraints and a guaranteed fixed triple outside all moving cliques. Upper bound remains12.
