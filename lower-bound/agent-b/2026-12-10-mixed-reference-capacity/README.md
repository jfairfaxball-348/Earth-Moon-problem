# Mixed four-reference capacity: count the components, not just the edges

A new labelled **63/361** graph is exactly ten-chromatic, with no literal K9 and with no universally adjacent fresh guard on the four references. It is nevertheless **nonbiplanar**, by a stronger detached-boundary obstruction that does not depend on its particular drawing. The capacity construction gives a concrete benchmark for a genuinely overlapping successor.

## Labelled colour proof

The [48/260 A/B source](../2026-12-09-four-interface-k8/) supplies four actual distinct reference colours at 13,23,33,43 in every nine-colouring. Add a seven-site clique and a disjoint eight-site clique, then add a cross-edge exactly when its endpoints are permitted to use a common reference colour. In the certificate each site's allowed reference names are the set bits of its mask. Add real reference spokes to the *other* named colours. No new site sees all four references.

The five anonymous colours cover at most two sites each because each new shore is a clique. The eligible set for any particular named colour is itself a clique, so each of the four named colours covers at most one site. Thus nine colours cover at most 14 of the 15 new sites. An explicit ten-word supplies the upper bound. The 19-vertex auxiliary graph on the four references plus the fresh body has only 101 edges, below its raw Euler bound of 102; that naive check does not decide it.

## An all-order restriction for detached components

The four old lobes are each connected on either page by their internal 12/59 density. Cross-lobe edges run only between their two actual tips from the K8. No external same-page path can join a lobe's reference to either of its tips, since contraction would create the excluded universal-vertex 12/60 graph (the [existing selector argument](../2026-12-09-four-interface-k8/)).

The two old lobe-component partitions cover every pair, so at least one page has all four old lobes in one component: if one partition has two or more classes, all crossing pairs must be joined in the other. The second page has at most two classes. If it had three classes, the first page would contain all cross-edges among three chosen tip pairs; contracting each pair's internal lobe path gives a nonplanar K6 on that page. If its two classes each had size two, the first page would contain a literal K4,4. Thus any two-class page has sizes 1 and 3.

A component of the detached body on a page can touch at most one actual reference per old component class. Otherwise the new component, plus a route between the old lobes that first enters the target lobe at a tip, completes a forbidden exterior reference-to-tip path. Now restrict the page to just the detached body and the four reference sites:

- The connected old-class page has at least **four** components in this restriction.
- The other page has at least **three**, since the three references of its large class cannot be connected to one another; if it too has one old class, it has at least four.

A planar graph with n vertices and at least c components has at most 3(n−c+1)−6 edges if n−c+1≥3. Apply this on the two pages with n=h+4, where h≥2 is the detached body order. The two edge budgets together are at most **6h−3** (or 6h−6 when both old classes are connected). The capacity target above needs 101 such edges, but h=15 permits at most 87. This proof uses only the actual source frame and fresh contacts, not an assumed rotation.

A second useful screen is that the induced graph on fresh sites that each see three references is **five-colourable**. Each such site must see the singleton-class reference, allocate one spoke to the connected page and two to the other. On the first page its components are outerplanar (each has one common reference). On the second page they have maximum degree two (they share two references, and an internal three-star would give K3,3). The union is four-degenerate. This is why a dense obstruction with only triple-contact sites cannot work here.

**Construction constraint:** use true shared private sites or thin the old reference source, so that the compulsory component counts no longer apply. Merely swapping which named hue an otherwise detached site omits does not open those pages. The labelled exact-ten benchmark and its verifier record this distinction without claiming a witness.
