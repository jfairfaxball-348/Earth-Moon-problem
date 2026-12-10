# Actual list paths mounted on sparse nine-chromatic donors

The earlier [three-seat list paths](../2026-12-10-triangle-to-list-path/) used
a dense 15-vertex authority. Here the physical path is mounted on old sparse
Hajós donors, without changing any of the donor's abstract edges. The two
actual path edges are on opposite pages. Receivers may also contact earlier
receivers, not just copies of the donor.

- **32/159**: one three-seat receiver on the 29/134 donor.
- **40/194**: two receiver mounts on distinct 37/169
  donors.
- **43/219**: two receivers over one 37/169 donor, with three actual
  cross-receiver edges. The newest receiver uses two earlier sites among its
  contacts.
- **46/244**: a three-receiver assembly. Its last path uses five actual
  edges to previously installed receivers.

Each mount retains an actual edge whose removal permits a specified proper
nine-colouring with its endpoints equal. In that fixed old colouring the
new path lists are `{a}, {a,b}, {b}`, where `a` and `b` are distinct. The
two leaves then block both choices at the center. More generally for this
eight/seven/eight attachment profile every leaf list is nonempty and the
centre has at least two colours. A fixed old colouring fails to extend
exactly when the two leaves have different singleton lists and the centre's
list consists of those two colours. The veto is a property of the whole
path; no single receiver runs out of colours on its own.

These graphs **still admit nine colours**; none is a lower-bound witness.
The growth step demonstrates actual geometric reuse of earlier receivers
over a substantially sparser donor. It does not identify the remaining
number of ordinary colourings or their proximity to contradiction.

Run `python3 verify.py`. The verifier rebuilds the 9-chromatic sources by
literal Hajós splices of K9 or K6 joined to C5; the splices inherit the
ordinary non-8 proof. It replays the supplied spherical rotations and
checks the witness before and after the selected path edge is installed.
