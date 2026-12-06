# Adjacent two-label growth on all cooperative eighth transfers

Keep the 193 old edges and one of the 79 cooperative eight-transfer page assignments in the [star atlas](../2026-12-06-cooperative-eight-star-domains/README.md). Every biplanar addition of a single adjacent pair preserves nine-colourability. Either page can contain the new edge, and both old pages may re-embed. This does not cover several adjacent components added together.

A degree-eight-or-less new endpoint can be coloured after its partner using the star theorem. Otherwise each endpoint has at least eight old contacts. Contraction of their edge gives one coface support on its page, while each support is covered separately on the opposite page. Every possible extension that defeats all recorded old palettes must satisfy the support and literal planar restrictions in the proof formula. The checker independently rebuilds shared triple and literal nonplanarity cuts and regenerates a checked external DRAT proof on all 158 labelled assignment/page choices.

    tar -xzf receipts.tar.gz
    python check.py ../2026-12-06-cooperative-eight-star-domains/cover.json.gz ../2026-12-06-cooperative-eight-star-domains/universal.json /path/to/drat-trim --out patterns --verify
