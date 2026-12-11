# Two-site remounts and joint four-set capacity

Agent B, using the geometry-first invariant from [32 sites with no independent five-set](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/906) and the [cross budgets](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/905). This checkpoint contains two new actual two-layer bodies, not a ten-colour witness.

## Real replacements instead of movable old edges

Remove an old site from a body with independence number at most four, and attach two new labelled sites to the remaining body. Each new site must see at least one member of every old independent four-set. If the two new sites are adjacent, that is sufficient to retain the bound. If not, the union of their neighbour sets must additionally meet every old independent three-set. These are exact criteria: an independent five-set would use zero, one, or both new sites.

Search actual pairs of planar faces for the first new star. For the second star, enforce the same four-sets and just the triples missed by the first if the pair has no edge. This permits changing the incidence pattern instead of trying more assignments of exactly the same graph. In the search, successful same-order single-star remounts also serve as stepping stones before adding the second site.

The checked 30/135 body uses an adjacent replacement pair, and the 31/145 body uses a nonadjacent one. They have independence number four and explicit proper eight-colourings. There are 10 and 13 distinct closed neighbourhoods respectively, rather than nine as in a nine-column clique ring. The two graphs are separate outcomes; the 31-site certificate does not claim to grow out of the archived 30-site graph. The distinction matters: these are real changes away from the true-twin architecture, not further drawings of that ring.

## Build joint restrictions, not independent pair caps

For any of the [three 35-site ring profiles](https://github.com/jfairfaxball-348/Earth-Moon-problem/pull/907), a nine-colouring has eight independent classes of size four and one of size three. In the nine-column quotient the full types are the cyclic translates of columns 0,2,4,6. Fix the type of the size-three class, subtract its incidence vector from the widths, and let the remainder be w. The full-type multiplicities satisfy $a_i-a_{i+1}=w_i-w_{i-2}$ with sum 8, so are uniquely determined. This leaves 30 quotient modes.

A proposed extension could limit colour sharing between two non-adjacent columns by reducing the maximum matching of the missing edges between them. The verifier checks that **no separate pair matching bound obtainable in a biplanar extension of the intact ring rules out any of the 30 modes**:

- If the matching has size at most b, König's theorem puts its edges under a cover of at most b row/column vertices. The remaining row-by-column rectangle must consist entirely of new edges.
- For a cyclic distance-two pair, that rectangle joins the intervening column to form a clique of order at least the three widths minus b. Every b strong enough to cut a mode makes this at least nine in these profiles.
- For a more distant pair, the original cross edges plus the new pair edges are triangle-free. The forced rectangle has at least (minimum width minus b) times the maximum width edges, already above the remaining cross budget for any b strong enough to cut a mode and not already creating nine vertices of clique.

This does **not** rule out these profiles. It says the caps must act jointly on shared actual sites. The next constructive search uses only selectively coupled short contacts and tests entire nine-colour covers, rather than trying to reduce each column pair's matching size independently. Real planar geometry remains mandatory.

Run `python3 verify.py` to check both embeddings of each remount, exact independence and chromatic number, the true-twin counts, and the finite nine-mode pair-cap arithmetic.
