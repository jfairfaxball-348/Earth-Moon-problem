# Global list-core block deficit allocation and actual Gallai-only root charge

31 Dec 2026, ~23:30 UK. **Universal bound remains 12.** Direct arbitrary-order unavoidability obligation: for arbitrary globally vertex-minimal edge-maximal biplanar non-11-colourable G, arbitrary induced high graph H, and ANY original d11 root u and deletion colouring f, turn the actual fixed-high list-critical support C of GLOBAL_LIST_CRITICAL_CORE_BLOCK_COST.md into an original-vertex charge. The prior charge used all slack vertices as possible boundary blockers. Here decompose the ENTIRE actual core into blocks, allocate its one-unit local slack exactly, and charge every high-free root whose full core blocks are Gallai to high contacts or actual non-Gallai blocks. This is necessary for every such C, not a sufficient repair hypothesis. No order enumeration. No claim of external novelty.

## 1. Exact bad-palette accounting at ALL cuts of one actual core

Recall U comprises original d11/12, H original d>=13. Fix f(H) from ANY proper G-u colouring and define A_v as palette11 minus high-neighbor labels. Choose ANY inclusion-minimal induced non-A-colourable C in U; it contains u and is connected. Write Z=U-C, k_v=number high neighbors, h_v=number distinct high labels, r_v=k_v-h_v, z_v=number Z neighbors, delta_v=d_G(v)-11, and
   s_v=d_C(v)-|A_v|=delta_v-r_v-z_v in {0,1}.
Every proper induced subset of C is A-colourable. All original d11 in C tight, z=0; every slack vertex is original d12, r=z=0. Consider |C|>=2 (singleton has no nontrivial blocks).

For a cutvertex w of C and each incident block D, let V_{D,w} be the vertex set of the component of C-w on the D side. These sides partition C-w, one per incident block. Set t_{D,w}=d_D(w), where all w-neighbors in the side lie in D. Define the actual bad palette
   B_{D,w}={c in A_w : no proper A-colouring of C[V_{D,w}] can avoid c on all its w-neighbors}.
Since C-w is colourable, fix any proper colouring of this side. Each bad colour must occur on one of its t contacts, so b_{D,w}=|B_{D,w}|<=t_{D,w}. Independently colour all the sides: if any c in A_w were in no bad set, they could all avoid c at w and extend C. Thus the union of the bad palettes is exactly A_w. We obtain the EXACT identity
   sum_D (t_{D,w}-b_{D,w}) + (sum_D b_{D,w}-|A_w|) = s_w.     (1)
Both summands are nonnegative. In particular, at a tight cut all sets are full-sized and pairwise disjoint. At a slack cut there are precisely two possible types:
* size loss: exactly one incident block palette has size t-1; all palettes pairwise disjoint;
* overlap loss: every size is t, and exactly one colour belongs to exactly two palettes; no other overlap.
This includes arbitrary numbers/sizes of branches with no independence assumption on colour choices within a branch. Each bad palette has at least one EXCLUSIVE colour: otherwise removing any vertex from its side cannot make C colourable (all w colours remain blocked in other sides), contrary to induced minimality.

For an incident block D write E_{D,w}=A_w minus union of all other side bad palettes. This set equals the colours exclusive to B_{D,w}. In size-loss case E=B for all D; overlap case each of the two affected E sets has size t-1, all others t. No deficit at tight cuts.

## 2. All blocks have actual degree-list obstructions; allocate each slack at most ONCE

Root the block-cut tree at ANY block D0. At each noncut vertex of D assign list A_v. At a cutvertex w, on the unique block on the root side of w use list E_{D,w}; on ALL other incident blocks use the full B_{D,w}. In particular each nonroot block uses full B at its parent cutvertex and exclusive E at its other cutvertices.

**Every block is uncolourable from these assigned lists.** For root block D0, a proper such colouring extends into every branch at every cutvertex by definition of E; impossible. For nonroot D with parent cutvertex w, a proper such colouring extends all branches away from w at its other cutvertices by exclusivity. It then colours the entire D side with w assigned a colour in B_{D,w}, impossible by definition. This argument is independent of whether any actual side colouring is unique.

All assigned lists have size d_D(v) or d_D(v)-1. A noncut v contributes its original s_v. At each cut v:
* size-loss case assigns one unit exactly to the unique deficient block, for every root choice;
* overlap case assigns one unit to the parent-side block iff that block is one of the two overlapping palettes; it assigns zero otherwise.
Thus the sum over ALL blocks of all their list deficits is at most |S|, where S={v in C:s_v=1}. Any block that is neither a clique nor an odd cycle (call it non-Gallai) must have a positive assigned deficit: otherwise the standard degree-choosability theorem would colour the block. Consequently for EVERY rooting the non-Gallai blocks have a matching to DISTINCT original slack vertices incident to those blocks (choose one assigned deficit per block). In particular
   m_N = number non-Gallai blocks of C <= |S|.       (2)
This is a genuinely common allocation for the entire actual C, not an addition of inconsistent palette shifts or of separate deletion states.

Stronger root-independent observation: each non-Gallai block D must contain either a noncut slack or a size-loss cut whose unique deficient bad palette is its D palette, OR at least TWO overlap-loss cuts at which D is one of the overlapping pair. Otherwise if no fixed deficit and only one possible overlap deficit, root the tree on the other side of that overlap cut: D gets its full degree-size palette there, and exact degree lists everywhere else, contradiction. If no overlap cuts root anywhere. Weight a fixed-deficit cut or noncut slack by 1 on its unique block, and an overlap cut by 1/2 on each of its two possible blocks; total global weight |S| and every non-Gallai block has weight at least 1. In particular two non-Gallai blocks cannot each rely solely on the same single slack vertex, even if they meet at that cut. A block with exactly one slack and non-Gallai type must receive a fixed deficit there (not overlap dependence).

## 3. Apply the same budget to each slack vertex's simultaneous tight-component interfaces

This useful consequence uses C itself, not an arbitrary proposed interface. Let T=C-S. For ANY w in S, fix any actual proper A-colouring of C-w, preserve the colours of S-w, and let B_i be the components of T that meet w. Put t_i=|N(w) intersect B_i| and t=sum t_i. The list A'_w after forbidding the fixed S-w neighbours has size >=t-1, since |A_w|=d_C(w)-1. Each B_i is colourable with S-w fixed (from the deletion colouring). Its lists at w contacts have size >=d_{B_i}(v)+1 and at other vertices >=d_{B_i}(v), because T tight.

Let K_i be the colours in A'_w which B_i cannot accommodate at w. They cover A'_w, since all other B components stay colourable. Each K_i is a subset of the t_i contact colours in every permissible colouring of B_i, so |K_i|<=t_i. Exactly
   sum_i(t_i-|K_i|) + (sum_i |K_i|-|A'_w|)= t-|A'_w|<=1.   (3)
If |K_i|=t_i, give w list K_i and keep the residual lists on B_i. This is an uncolourable list assignment of sizes >= degree on B_i+w. Hence B_i+w MUST be a Gallai tree, by degree-choosability (also actual lists must all attain the corresponding degree; otherwise a connected degree-list graph with one extra colour extends greedily). Therefore **each slack vertex has at most ONE tight component B_i for which B_i+w is non-Gallai**, and if that occurs it uses all its unit loss: its bad set size t_i-1, all others full and disjoint, |A'_w|=t-1. At such a w, the colours on contacts of every other B_j are as a set fixed and all distinct in EVERY permissible recolouring of B_j with S-w fixed. All these sets are mutually disjoint, disjoint from the deficient bad set, and exactly cover their part of A'_w.

This is an unconditional simultaneous necessity in every actual fixed-high core. It refines the previous block-shift condition: if a slack vertex touches a noncut vertex of a paired K6/K7 tight arm and has >=2 contacts in that tight component, adding w cannot give a Gallai tree. Indeed the previous shift theorem rules out >=3 contacts already; for t_i=2 and a noncut contact v of block D of size>=6, a Gallai B_i+w would have its cyclic block containing w and the path between its two distinct contacts. That path starts through the large block D unless both contacts coincide (they do not); if the other contact lies in D, the enlarged block contains D and w, but w has only two contacts and cannot complete a clique of size>=7. If the other contact is beyond D, the enlarged block contains D by block maximality (a cycle through an edge of D and a path exterior to D merges it into the same block), again impossible for a clique with only two w contacts or for an odd-cycle block containing a K6. Thus such a two-contact arm uses the UNIQUE loss in (3), and no other tight interface at w can be non-Gallai. This is a global constraint on actual exterior assignments, not a successful-colouring calibration.

## 4. Charge actual Gallai-only roots in the FULL core, including slack in Gallai blocks

Now use the repo's no-low-K8 assertion (Theorem 16, partial independent audit only). Hence every clique block of C has order <=7. Let F be the set of vertices which are noncut in C and lie in Gallai blocks. For v in F, its entire C-degree is its single block degree <=6 (odd cycle degree2). Since d_G(v)-z_v>=11 (exact slack identity), its actual number k_v of original high neighbours satisfies
   k_v >=11-d_C(v)>=5.
Thus the SINGLE bipartite biplanar cross graph F,H gives
   sum_{v in F}(k_v-4) <=4|H|-8, hence |F|<=4|H|-8       (4)
when F nonempty (then |H|>=5). If F empty use the safe uniform bound |F|<=max(0,4|H|-8). No S term in (4); this includes noncut slack vertices in Gallai blocks. Higher weighted charge occurs at smaller blocks: k_v-4>=7-d_C(v).

Let R be the ORIGINAL d11 roots in C with no high neighbours and with EVERY incident block of C a Gallai block. This is a condition on entire C, not just induced T. Every such root has all neighbours inside C by its zero slack. Each of its two full page wheels lies in a clique block of C (wheel is 2-connected with triangles). The blocks must be distinct, since otherwise a clique would contain its full closed neighborhood of order12; their page links are disjoint and have lengths5,6. Hence R roots are exactly paired K6/K7 centers of this type, even allowing slack vertices within these two full Gallai blocks. The unique-center argument of GLOBAL_LIST_CRITICAL_CORE_BLOCK_COST.md applies without change to blocks of C: same page at two centers would give 2s-4 actual faces covering every face of the s-vertex induced page graph, leaving no vertices outside; different page assignments would give a shared mutual spoke, contradicting disjoint links. Therefore the 2|R| assigned blocks are all DISTINCT.

For any block D let a_D count its cutvertices of C. Write g=#Gallai blocks, m_N=#non-Gallai blocks. If C has at least two blocks, the block-cut tree has every cutvertex degree>=2 and every block incident to a cut. Thus sum_all a_D<=2(g+m_N)-2, and sum_nonGallai a_D>=m_N. Counting noncut vertices in Gallai blocks once,
   sum_Gallai (|D|-2)=|F|+sum_Gallai a_D-2g <= |F|+m_N-2.
Each paired root accounts for its own K6 and K7 term, (6-2)+(7-2)=9. Consequently
   9|R| <= |F|+m_N-2 <= max(0,4|H|-8)+m_N-2
        <= max(0,4|H|-8)+|S|-2.                         (5)
If |R|>0 then C necessarily has at least two blocks, as required. Otherwise the paired-root bound is vacuous if RHS negative. This improves the charge for these FULL-core Gallai-only centers: actual high-free original d11 roots either belong to a non-Gallai block of C, or the globally summed (5) applies. It does not count incompatible cores. It invokes no BK except optional next observation below, and the no-low-K8 bound for (4)-(5).

Additional conditional-on-BK fact: any leaf block D with unique cut w must have an original high contact at some noncut vertex. If not, all its noncut lists equal the full11 palette. D itself is biplanar and maximum degree<=12, so has ordinary proper 11-colouring by owner's BK premise. A global colour permutation prescribes any desired c in A_w, implying B_{D,w} empty, which contradicts the exclusive-colour necessity in (1). This applies even to non-Gallai leaf blocks, and is an actual all-order boundary requirement. It does not force high contacts in a 2-connected core.

## 5. Scope and next exact obligation

The all-order necessity advanced here is simultaneous independent accounting of the actual list-core block obstructions, not another catalogue of sufficient repairs: every non-Gallai block must consume a distinct existing slack among its own vertices, tight-component interfaces at each slack have at most one non-Gallai loss, and original high-free roots not in non-Gallai blocks obey the strong tree/high-contact count (5). No actual graph order limit. All proofs use only actual deletion colourability and the standard degree-list theorem, plus explicit dependencies for (4)-(5) and the final leaf statement. No new finite test.

**Still not a universal contradiction.** C may consist of one large non-Gallai 2-connected block containing arbitrarily many original d11 roots and some slack. Equations (2),(5) count blocks, not the number of roots within their interiors. Also C depends on f(H) and u; cannot sum (5) over unrelated high states. Do not treat |S| as high excess Q. Next all-order bridge is to charge the original d11 roots INSIDE each actual non-Gallai block to high contacts/excess (or show a simultaneous obstruction-free high state), exploiting that block has its own uncolourable lists with local deficits only allocated as above. If unable, pivot away; do not simply enumerate blocks or design more conditional local repairs.
