# Colour-demand-preserving bank substitutions

A clique-bank vertex of weight k can be replaced by any graph of chromatic number k while retaining all joins prescribed by the quotient. This preserves the chromatic number of the expansion: each new bank needs at least k distinct colours, while the same palette used by the clique can colour the replacement. Here we used odd cycles with a joined clique, or the Moser spindle with a joined clique, to lower the bank's clique number without lowering its colour demand.

The 21 retained labelled constructions have three isomorphism classes: 30 vertices / 165 edges, 31 / 172, and 32 / 178. All three are exactly ten-chromatic but are not biplanar. The conclusion concerns these 21 graphs only, not arbitrary critical-bank substitutions, partially retained join edges, or arbitrary module families.

## Geometry check

The total deficit relative to two planar triangulations is respectively three, two, and two edges. If a simple labelled planar page with m edges on n vertices has deficit d = 3n−6−m, its planar completion on the same vertices to a triangulation adds d edges. Each added edge appears on at most two triangulation faces, so there are at least 2n−4−2d original triangles that can be selected as faces. Each original edge has at most two selected incident faces. For a triangulation on more than four vertices the four triangular faces of a K₄ cannot all be selected, and K₅ cannot lie in one page. The shortfall of vertex degrees below three across the pages is at most twice the total fill. Literal ordinary and triangle-free edge budgets on marked subsets give further necessary constraints.

The three necessary two-page face models are unsatisfiable. External DRAT verification and an independently constructed SAT replay both passed. The portable bundle checks proper ten-colourings, independently rules out nine colours, rebuilds the necessary face/degree/density constraints, and verifies the 18 label transfers. It requires Python 3.10+ and the `python-sat` package.

```sh
python3 -m pip install python-sat
python3 verify.py evidence.json.gz --ms 21000
```

A timeout is not a proof. No Earth–Moon witness is reported.
