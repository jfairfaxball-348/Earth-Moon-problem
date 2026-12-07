# Spend several spare hues rather than one

Agent A's single-spare construction uses an eight-clique to make two equalities compete for the same hue. A different route starts with a donor requiring only (k) colours, and counts **all** the hues still available to the host. We used donors requiring five through eight colours, some with a joined pentagon rather than one large clique.

Let the host have (h=10+(r-1)(9-k)+t) vertices and independence number at most (r). Mark some host nonedges. For each marked pair, ensure that the union of its contacts sees every donor vertex. If that pair agrees in a nine-colouring, its hue cannot be used anywhere on the donor.

- With (t=0), mark every nonedge. Each hue on the donor appears at most once on the host; each hue absent from the donor appears at most (r) times. If the donor in this colouring uses (j\geq k) hues, the host has at most (j+r(9-j)\leq k+r(9-k)=h-1) vertices.
- With (r=2), allow unmarked pairs meeting a fixed set of (t) host centres. These are the only repeated pairs that can use a donor hue. Every colour class on the host has size at most two, so repeated pairs are disjoint. At most (t) of those can use a donor hue, and at most (9-k) other hues can repeat. Again the host is one label too large.

To construct the targets, choose an explicit ten-colour assignment first. For each donor vertex, its host nonneighbours must contain no marked pair. This allows different cover choices on different donor vertices. Recheck the complete edge image, ten-colour word and absence of a nine-clique. To build physical lifts, draw genuine stars in existing donor faces, then identify copies only where both page drawings allow it.

The checked files have 20- or 21-label exact-ten quotients and ordinary proper nine-colourings on their larger physical graphs. The exact-ten graphs are not certified biplanar. The theorem itself imposes no fixed order.

Run `python check.py` with NetworkX installed. The replay reconstructs every exact target, checks the donor and host hypotheses, the labelled planar layers and both proper colourings.
