/*
 * eulerfilter.c -- for each graph6 H (complement F of a candidate G), test the
 * hereditary Euler bound of biplanarity on every vertex subset:
 *     e_G(X) <= 6|X| - 12   for all X with |X| >= 3,
 * equivalently e_H(X) >= C(k,2) - 6k + 12.  Graphs violating it are written to
 * stdout prefixed by "X " with the violating subset (bitmask); passing graphs
 * are written prefixed by "P ".  n <= 24.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static unsigned adj[32];
static int N;
static short *eX;

static void parse(const char *s) {
    N = s[0] - 63;
    memset(adj, 0, sizeof adj);
    const char *p = s + 1;
    int x = 0, b = 0;
    for (int j = 1; j < N; j++)
        for (int i = 0; i < j; i++) {
            if (b == 0) { x = *p++ - 63; b = 6; }
            b--;
            if ((x >> b) & 1) { adj[i] |= 1u << j; adj[j] |= 1u << i; }
        }
}

int main(void) {
    char line[512];
    eX = malloc(sizeof(short) << 24);
    while (fgets(line, sizeof line, stdin)) {
        line[strcspn(line, "\r\n")] = 0;
        if (!line[0] || line[0] == '>') continue;
        parse(line);
        unsigned full = 1u << N;
        eX[0] = 0;
        unsigned viol = 0;
        int found = 0;
        for (unsigned X = 1; X < full; X++) {
            int v = __builtin_ctz(X);
            unsigned Y = X & (X - 1);
            eX[X] = eX[Y] + __builtin_popcount(adj[v] & Y);
            int k = __builtin_popcount(X);
            if (k >= 3) {
                int need = k * (k - 1) / 2 - 6 * k + 12;
                if (eX[X] < need && !found) { found = 1; viol = X; }
            }
        }
        if (found) printf("X %s %u\n", line, viol);
        else printf("P %s\n", line);
    }
    return 0;
}
