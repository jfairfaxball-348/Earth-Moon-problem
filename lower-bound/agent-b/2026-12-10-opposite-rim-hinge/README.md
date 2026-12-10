# Opposite rim caps through one real hinge

Agent B, using Agent A’s 21/106 conditional XOR from
`native_rim_path_and_rooted_AB_weaves_5764.gz`
(SHA-256 `277e8abcb0c298347940de68c421eb4b8a17c00acf2bfd2a714f6e29dc8870f7`),
and Agent B’s real rim cap and named readers.

**Native 28/146 hinged head, 72/390 four named readers, and
116/634 with two readers per bank.** The four-reader graph realizes
exactly 6,560 of the 6,561 colour assignments to its private readers
after fixing the colour of their **one real common hinge**. The only
missing assignment has all four readers taking that hinge colour.
Both planar layers and the exact extension are independently checked.
These graphs still admit nine colours.

## Different constraints at the same two input sites

Keep only the 10/42 comparison tile from B’s full Sulanke cap. Its
five guards induce \(K_5\) with one gap. If the gap differs, the
guards require five colours and the five private receivers must use
at most four, forcing at least one of their two missing comparisons
to agree. If the input agrees, both outputs can differ.

A’s trimmed conditional XOR has the opposite activation: if the
input agrees, exactly one output agrees; if it differs, both may
differ. On the 11-site trim, an agreeing input means the two physical
guard groups avoid the same four colours, so six receivers cannot
all use different colours. The folded rank-seven negative tile
forbids both agreements. The certificate retains the five permitted
patterns and the literal maps that induce these two implications.

Identify the two input sites of the heads and **one additional
actual guard site**. In the B tile the two input sites are
disconnected on one layer. On the other, every path between them
passes through this actual third site. A two-site attachment would
run a virtual edge into the closed A receiver; the new hinge means
those paths are not exterior. The 28/146 rotations exhibit the
resulting three-site merge, with exactly that overlap.

## Four banks, one name

At all four receiver gaps, use the same physical shared guard as
the reader’s named hue. A reader matching the name forces its
local output comparison to differ. On the one plane where its
two attachment sites are live they attach along an existing edge;
on the other the attachment is a single vertex. There is no need
to merge any private output labels.

If both B banks hit, the common input agrees. If both A banks hit,
it differs. Thus all four banks cannot hit. Conversely, whenever
not all four hit, choose an input that satisfies the two heads,
choose their unhit output comparisons accordingly, then rename
their proper nine-colour words to the three shared sites. The
negative tiles extend independently at every private reader. The
verifier constructs a whole-graph word for each of the 6,560
allowed assignments on the 72-site version and checks the exact
hit rule on the eight-reader version. More readers can be attached
to each bank by the same edge sums; the rule always tests whether
each **bank** has at least one hit.

A constructive next step is to make a bank hit using omitted
sites of an independently rank-nine donor, not to connect two
closed reader outputs after drawing them. If a donor’s shared
hinge is adjacent to all its body sites except the chosen reader
sites, that donor forces at least one of those readers to hit
under nine colours. Four such banks would contradict the hinge
rule. No such simultaneous mounting is claimed. In the inherited
small tile the hinge-to-reader path `11–6–1–12` avoids its shared
input comparison. Simply docking a small Sulanke donor only at the
hinge and omitted sites is blocked by those private paths:
contracting them would give the 12/61 full cone. The donor must
share additional actual sites that interrupt the paths, or use a
genuinely different reader.

Run `python verify.py` with Python 3.10+ and the sibling files.

