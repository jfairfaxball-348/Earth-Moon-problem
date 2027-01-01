# Global maximum-independent-set core exchange: one common low-degree boundary budget

1 January 2027, 12:25 UK. **Universal bound remains 12.** Unconditional, arbitrary order and arbitrary H. Direct obligation: force a contradiction in a minimum biplanar non11-colourable graph by removing an independent set chosen globally to minimize remaining original degree-11 tight vertices, then using the actual unavoidable 11-critical residual core. This does not require a prescribed root, a fixed carrier order, or a new local colouring repair.

## 1. Choose the independent set globally; every residual critical core has private original low roots

Let G be an arbitrary globally order-minimal edge-maximal biplanar non11-colourable graph, and L its original degree11 vertices. Choose I a maximum-cardinality independent set, among all such sets minimizing

    M(I) = |{v in L-I : |N(v) intersect I|=1}|.

Write t(v)=|N(v) intersect I|, L_j={v in L-I:t(v)=j}. Since I is maximal every exterior vertex has t>=1. G-I cannot be 10-colourable (restore I as colour11), is at most 11-colourable by minimum order, and contains an actual 11-critical induced core K. Fix ANY such K, not a chosen order or restricted H.

For every v in L intersect K, its residual degree is <=11-t(v) and criticality needs >=10. Thus t(v)=1, d_K(v)=10, and ALL its original neighbours outside I belong to K. Write p(v) for its unique owner in I. The original-low set A=L intersect V(K) induces a Gallai forest (also true for the entire degree10 set in K). For each s in I define P_s={v in A:p(v)=s}; retain only nonempty P_s. In fact the FULL private neighbourhood {v outside I:t(v)=1, p(v)=s} is a CLIQUE: if two private vertices were nonadjacent, remove s and add both, contradicting maximum cardinality. Hence all P_s are cliques, each size<=7 by original biplanar no-K9 (s is complete to P_s). No-low-K8, if accepted, further bounds size<=6 when s original low, not needed below.

This is a direct leverage of *maximum* rather than merely maximal independent sets. The closure of A under original exterior adjacency to its members will be the exact exchange accounting mechanism.

## 2. Exact singleton exchange identity

For any s with nonempty P_s and ANY v in P_s, exchange I'=I-s+v, another maximum independent set. All other original low vertices w outside I union {v} have t'(w)=t(w)-1_{ws edge}+1_{wv edge}.

- v is removed from M (was original L with t=1).
- s is added to M iff s in L (has exactly one new I' neighbour, v, since old I independent).
- A previously ineligible original low w can become eligible iff t(w)=2, adjacent s, not adjacent v. In fact EVERY original w in L_2 adjacent s is nonadjacent v: all non-I neighbours of v belong to K and L_2 cannot belong to K. Thus gains are exactly L_2 intersect N(s).
- Previously eligible original low w other than v can be lost iff t increases 1 to2, i.e. w adjacent v but not s. Every such w belongs to K by closure, hence lies in A-P_s. Conversely each v-neighbour in A-P_s has owner other than s and is lost. t' cannot be zero because I' is maximal; equivalently other private vertices of s are pairwise adjacent to v.

So there is an exact identity in ORIGINAL vertices:

    M(I')-M(I)=|N(s) intersect L_2| - |N(v) intersect (A-P_s)| -1 + 1_{s in L}.

Minimality of M entails, SIMULTANEOUSLY for every s and every v in P_s,

    |N(s) intersect L_2| >= d_{A-P_s}(v) + 1_{s notin L}.       (1)

In particular this forces a supply of original low11 vertices outside ANY residual core: L_2 can NEVER belong to K. Note that original degree12 vertices cannot pay this identity. We are counting original labels/vertices, not unequal numbers of deletion-colourings, and all the constraints refer to the same actual extremal I and same K.

## 3. A global charge with no double counting across owners

Let O={s:P_s nonempty}, O_*={s in O: some edge of A has one end in P_s and one in another P_t}, O_n=O-L. For each s take the maximum of (1) over v in P_s. Sum over s. Every w in L_2 has exactly TWO neighbours in I, so pays at most two terms in this single global sum:

    2|L_2| >= |O_n| + sum_{s in O} max_{v in P_s} d_{A-P_s}(v)
            >= |O_n| + |O_*|.                             (2)

Also max >= average. If E_cross denotes original A-edges between different owner cliques then

    2|L_2| >= |O_n| + sum_{uv in E_cross} (1/|P_{p(u)}| + 1/|P_{p(v)}|)
            >= |O_n| + (2/7)|E_cross|.                     (3)

For each connected component C of G[A] involving >=2 owners, every one of its owners is in O_* (each P_s clique lies in a single component), so

    2|L_2| >= |O_n| + sum_{C : >=2 owners} #owners(C).

Consequently at least |A|/14 minus the contribution of single-owner low components in original L_2, with an additional half-unit per non-L owner. This is one shared incidence count across arbitrary overlapping original regions, not per-root charge repeated at many high vertices. In particular if L_2 empty, every owner of A belongs to L and every connected component of G[A] is a private clique. In that case each C union its owner s is itself an original degree11 clique; useful when paired with the no-low-K8 theorem, but not a contradiction in general.

## 4. Full simultaneous exchange inequality for arbitrary independent selections

Let X be ANY independent subset of A. The private cliques imply at most one representative per owner. Put Y=p(X), so |Y|=|X| and each y in Y has exactly one X-neighbour. N_I(X)=Y by privacy, hence I'=I-Y+X is independent, of maximum cardinality, and M(I')>=M(I).

For any surviving w outside I union X, define a(w)=|N(w) intersect Y|, b(w)=|N(w) intersect X|. Then t'=t-a+b. Every original non-I neighbour of any x in X belongs to K, so b=0 for every w outside K outside I. Moreover each w in A-X has t=1, a(w) in {0,1}, and maximality of I' forces b>=a. Thus:

* Removed representatives cost |X| from M. New owners contribute |Y intersect L| exactly since each has one neighbour in I'.
* Among A-X, eligibility is lost precisely when b>a.
* Among other original low vertices w outside I and K, no new X incidence is possible. Those with t=1 stay eligible (maximality); those with t>=2 gain precisely when a=t-1.

Therefore define, in ORIGINAL graph,

    Gain(Y)={w in L-(I union V(K)): t(w)>=2, |N(w) intersect Y|=t(w)-1},
    Loss(X)={w in A-X: |N(w) intersect X| > |N(w) intersect Y|}.

The exact arbitrary-order identity is

    M(I')-M(I)=|Gain(Y)|-|Loss(X)|-|X|+|Y intersect L|.

Hence for EVERY independent X in A, with arbitrary many owners, not just disjoint pairwise exchanges,

    **|Gain(p(X))| >= |Loss(X)| + |p(X)-L|.**               (4)

Each gain w is anticomplete to ALL chosen X automatically by actual residual core closure. Its full original I-neighbourhood, of size>=2, has EXACTLY ONE member outside Y; it is a boundary hyperedge of the original owner set. Gains with t>=3 cannot be claimed for an individual owner, and must be paid only once in the simultaneous identity. Loss counts each original w once even when several representatives touch it. This is a common-state global expansion constraint for the actual independent subsets of the residual Gallai forest A.

One can append a topological fan constraint from GLOBAL_DELETED_REGION_FAN_COVER_OBSTRUCTION: for every s and independent selection of enough neighbours of s, opposing-page invisible escape is obligatory. Here the gain and loss relations are defined on one extremal I,K, making it possible to apply such geometric constraints to the ACTUAL original owner incidence rather than unrelated root-colourings. Do not assume that imposing different fans preserves I or K.

## 5. What remains

The Euler budget is |L|=Q+24+2b_shared. This run has derived simultaneous inequalities inside that same original L resource, in particular the exact hyperedge-boundary expansion (4) for every independent transversal of any chosen private owner subfamily. It does not yet bound L_2 in terms of Q, guarantee that A is large, or rule out single-owner components. The actual residual 11-critical K might contain few original degree11 vertices; that possibility is part of the universal obligation, not a reason to assume A spans K. Next step: combine the actual residual low-degree10 Gallai forest (including original d12 with t=2), two completed plane links and owner expansion to force an impossible exchange or eliminate the residual high obstruction (conditional if the BK preprint used). No conclusion that maximum I alone solves the task. Universal bound remains12.
