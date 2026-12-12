# A directed palette gate with two real observed edges and two true apertures

This native **15/51** graph has actual observed edge (0,1) on page 0 and actual observed edge (2,3) on page 1. Its two certified six-port rim faces share the physical vertices 2, 3 and 4. The edge (2,3) is real on page 1; the other rim uses a one-site detour instead of pretending that edge belongs to both pages. There are eight semantic old sites, one spacer, and a literal K6 of six private sites.

The alternating guards are the actual pairs (4,5) and (6,7). With a marked clique edge present, the old word fails to extend exactly when

- colours at 0 and 2 match, and colours at 1 and 3 match;
- guards 4 and 5 match, and guards 6 and 7 match;
- those four colours are distinct.

This is a **directed alignment** veto, not an unordered-palette veto. Under the opposite orientation, the mixed contact rows need not cover four hues and a nine-colouring can extend. The exact rule eliminates one of 488 normalized patterns of the eight semantic ports, regardless of the spacer's colour and all six private colours.

Every private site has four old contacts, hence at least five colours available. Hall fails for its K6 only when all six available lists are identical five-sets. The independent replay tests that condition on all admissible port words; the wheel charts are genuine faces because all exterior sentinel triangles remain faces in their respective augmented planar rotations. With the marked edge removed, the private K6 minus an edge is 4-degenerate and extends every such old pattern from lists of size at least five. An explicit equal-end before-word and a proper full nine-colouring are supplied.

The gate can be placed on two actual old facial rims only when their shared labels and cyclic order agree. This is not a claim that arbitrary separately existing old observed edges support those apertures.

Run `python -S verify.py`.

## Actual native joint mount

The directed gate also mounts without new aliases on the prior 114-site K7 scaffold. A **120/662** full nine-core carries both separately drawn reserve edges: explicit words activate either one of the two designated pin patterns while the other full receiver is present, and both pin patterns extend together with both reserve edges deleted.

More importantly a **120/660** full nine-core really shares K7 interior labels **108 and 113** with the boundary of the K6 gate. A separate **120/660** contact refinement uses one actual common interior site, 108, and certifies a genuine **joint** loss. For a fixed pattern on only 16 old actual contact labels, each receiver separately extends (the same contact edges to site 108 are kept in both tests). The first permits only colour 1 at 108; the second permits only colour 6 there. Their actual shared site makes the two extensions incompatible. This is proved from the physical old adjacencies by exact list matching, with no colours fixed on the other old labels. Both planar rotations, the valid equal-end before-word, and a different ordinary nine-colouring of the assembled graph are supplied. The pattern still has to be forced, or all other patterns covered, to raise the bound.

Run `python -S verify_mounts.py` for the native drawings and exact independent/joint tests.
