# A native 24/109 nested palette with six exact modes

The compact quiet OR and the three-site NAND now occupy the same actual graph, sharing three labels. The two outside inlet vertices 9 and 10 stay disconnected on every physical sheet; both rotations are supplied. This is a true nested attachment, not identification of a nonplanar virtual quotient.

When the outside inlet colours agree, the exact partition language on the five marked sites ((5,6,8,7,11)), in that order, is:

```
00112  00122  00123  01221  01222  01223
```

Repeated digits mean equal colours; no fixed external colour names are assumed. All six states come with full ordinary nine-colourings. The independent verifier decomposes the language on the three actually shared labels: the literal (K_9) minus two disjoint edges forces at least one of its two gaps to match, and the NAND's four-port projection is checked on its own sixteen labels. Each compatible pair of boundary partitions can be glued by permuting colour names. It follows that these are all the modes, not a sample from one solver.

Two modes explain why comparing only the existing five marked sites cannot finish: in `00123` the only equal marked pair is the first old gap, and in `01223` the only equal marked pair is the second old gap. Adding both inequalities would be necessary for this restricted type of closure. Adding even one literal gap comparison to this quiet outer fork would, after identifying its disconnected inlet labels, leave a literal K9. Future additions should therefore involve real extra guard sites or trade contacts, rather than simply adding the two abstract comparisons.

Run `python -S replay.py`. This construction admits nine colours. It is not a new lower bound.

## Why a purely private repair of the inner gate buys no leverage

At the three shared labels (a=5,b=6,p=8), the outer fork with its own inlet equal supports exactly (a=b
e p) and the all-distinct partition. Thus an inner replacement, overlapping *only* at those three labels, can exclude the outer equal-inlet branch only if it excludes both partitions itself; otherwise colour-name permutation glues the two words. If that replacement retains the real edge (bp), then every ordinary nine-colouring of it must have (a=p), or it has no nine-colouring at all. If it also retains the verified cofacial (ap) seat, inserting (ap) would already produce a witness in the inner graph without the outer fork. This is why placement work is putting real edges or identifications **across** the interface rather than just tightening a private inner replacement.
