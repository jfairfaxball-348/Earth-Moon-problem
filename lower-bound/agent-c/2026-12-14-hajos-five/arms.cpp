// Reproduce the two-join arms from the one-plus-two theorem.
#define HAJOS_FOUR_NO_MAIN
#include "../2026-12-13-hajos-four/four.cpp"
#undef HAJOS_FOUR_NO_MAIN

int main() {
    prepare();
    assert(lefts.size() == 11190);
    for (const auto &[a, S, x, b, c, Y] : lefts)
        cout << a.g.code() << " " << a.r << " " << a.a << " " << a.p << " " << a.q << " " << a.t
             << " " << x << " " << b << " " << c << " " << Y << "\n";
}
