# Independent high-set product invariant and two-set residual degree budget

30 Dec 2026, 03:14 UTC. Connects all-order invariant approach to the original FOUR_HIGH_VERTICES maximal-independent-set programme. Unconditional identity; no assumption first independent set consists of degree11 vertices. Builds on [SIGN_FREE_COMPONENT_COLLAPSE.md](SIGN_FREE_COMPONENT_COLLAPSE.md), [GENERAL_INVARIANT_DESCENT.md](GENERAL_INVARIANT_DESCENT.md), and [QUADRATIC_HIGH_CLIQUE_TERMINAL.md](QUADRATIC_HIGH_CLIQUE_TERMINAL.md).

Let A be any independent set in a minimum-order non-11-colorable biplanar graph G, including arbitrary high vertices. For a∈A, t_a=d_G(a)−10≥1. With palette C of 11 labels define

    F_a = [z^t_a] product_{u∈N_G(a)}(1−z X_u) / product_{c∈C}(1−z c).

It is polynomial of degree t_a, homogeneous top (-1)^t_a e_(t_a)(X_N(a)), nonzero because neighborhood has d_G(a)≥t_a distinct variables. In any exterior coloring where a has no available label, every palette color occurs among its neighbors; rational generating function is then a POLYNOMIAL of degree d(a)−11=t_a−1, so F_a=0. In fact all coefficients of index≥t_a vanish. Since A independent, every coloring of H=G−A must leave some a without available color, else extends whole graph. Thus

    P_A=product_{a∈A} F_a

is an actual nonzero polynomial invariant on H of degree T_A=sum t_a. For original11 singleton factors this is just S−sum neighbor colors (up to sign). Crucially this works for arbitrary high vertices as well, with degree cost d−10; after multiplying individual signs, all top coefficients positive.

Let B⊂H be any independent set; for each b∈B write c_b=10−d_H(b) (may be negative; if B maximal after A, many ordinary b could have c_b=-1, not automatically nonnegative). Exact zero-shift residue descent through B yields actual invariant on R=G−(A∪B), with degree bound

    s=T_A−sum_{b∈B} c_b
     = sum_{v∈A∪B}(d_G(v)−10)−e_G(A,B)
     = e_G(A∪B)+cut_G(A∪B,R)−10|A∪B|.

No assumption on graph order, high graph degrees, or whether R colorings extend. The descendant may be zero; this is the central nonvanishing issue.

**Positive partial matching test.** If c_b≥0 for all eliminated b and there is a reserve vertex set U⊂R with no edges to B, restrict top descendant to U by setting all other exterior variables zero. Since B independent and neighbor variables of eliminated b are all outside B∪U, only exact coefficient X_b^c_b from each residue survives. Thus top on U is (up to sign) coefficient of product X_b^c_b in

    product_{a∈A} e_(t_a)(X_{N(a)∩(B∪U)}).

This coefficient is nonnegative with no cancellations. It is nonzero iff choose exactly t_a DISTINCT supported neighbors for each a, so each eliminated b chosen exactly c_b times and other tokens go to U. This is a capacitated bipartite network flow with capacity1 on a–neighbor edges, exact demands on sources, exact slot counts at B, and reserve U unlimited. If achieved, nonzero degree-s polynomial invariant on R follows. Previous linear-source matching is special case t_a=1. Here high vertices in the first independent set are allowed and contribute their true degree demands.

## Four-high K4 target

If A,B are successive maximal independent sets removing two different highs of a four-high K4, then R is 10-colorable (remove two remaining high classes in two further maximal independent sets, residual Δ≤8, Brooks) and all ordinary current degrees ≤10; current degree≥12 vertices form a clique. By QUADRATIC_HIGH_CLIQUE_TERMINAL, if any nonzero polynomial invariant of degree≤2 descends to R, contradiction. Thus the desired two-set choice has s≤2 and a nonzero residue. This is a global degree-demand statement, not a bound on graph order. It does not claim such A,B exist: the degree budget can be large and c_b negative for many vertices, and even small nonnegative s does not ensure residue nonzero. Need exploit actual criticality and optimum-set exchange to improve these counts or use shared-connector partial collapses before selecting B. No universal conclusion yet.
