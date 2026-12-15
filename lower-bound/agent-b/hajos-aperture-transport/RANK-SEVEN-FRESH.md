# The restored outlet reads a true non-clique seven-colour aperture

There is a stronger feature of the same 38/197 drawing, with **no additional edges or transfers**. Site 33 now sees all ten labels in the row with guard sites `[0,32,34,35,36]` and rim `29–30–8–7–31–29`. Their induced graph is the complete join of K5 minus edge (0,32) and a pentagon. Thus the row intrinsically requires seven colours, but has clique number only six. The complete original named seam (7,0,8) lies inside it.

Every nine-word uses **seven or eight** colours on the row. The lower bound is 4+3 from the two joined parts; the upper bound follows because their common neighbour 33 must have its own hue. This refines the statement that 33 is outside the three named seam colours: it is outside a seven- or eight-colour physical contact set. The tail of the graft still has both hinge and fresh modes. The four literal words show full independence of those two options and the two row ranks: each of `(hinge,7),(hinge,8),(fresh,7),(fresh,8)` lifts. Thus one must not treat the larger exclusion as automatically pinning the other bridge end.

```
python replay-rank-seven-fresh.py one-sided-fresh-reader.json rank-seven-fresh-reader.json
```

The added file retains the same plain graph, split and word, with the four witnesses. This is a native outlet for a seven-colour non-clique row, not an increase above nine.
