"""Finite cases of FIRST_STAGE_K8_HITTING.md. Run: python check_first_stage.py"""
from itertools import combinations_with_replacement
from check_conflict_bicliques import coefficient
import check_conflict_k44 as k44

# K4 shore 0-3 inside the clique 0-7, and an adjacent pair 8,9 of the other shore,
# complete to 0-3, each with at most one more edge into 4-7. Four cases up to symmetry.
BASE = [(u, v) for u in range(8) for v in range(u + 1, 8)] + [(u, t) for u in range(4) for t in (8, 9)] + [(8, 9)]
PAIRS = (((), '7326234532', 1), (((4, 8),), '7346143523', -1),
         (((4, 8), (4, 9)), '7526343243', -1), (((4, 8), (5, 9)), '4567460124', -2))


def main():
    k44.main()                                   # 41 joins and four ear patches, reused unchanged
    masks = sorted(k44.allowed_masks())
    pairs = list(combinations_with_replacement(masks, 2))
    seven = {p for p in pairs if sum(map(k44.omega, p)) == 7}
    eight = {p for p in pairs if sum(map(k44.omega, p)) == 8}
    assert seven == {(11, 63), (15, 63)} and eight == {(63, 63)} and len(pairs) == 45
    for extra, target, value in PAIRS:           # coefficient() also checks every exponent <= degree - 2
        assert value and coefficient(sorted(BASE + list(extra)), tuple(map(int, target))) == value
    print('PASS: clique-sum 7 pairs are', sorted(seven), '; four signed ten-vertex coefficients.')


if __name__ == '__main__':
    main()
