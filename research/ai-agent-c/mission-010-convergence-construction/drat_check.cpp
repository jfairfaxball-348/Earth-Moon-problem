// Independent forward DRAT checker (Agent C, mission 010).
//
// Usage: drat_check FORMULA.cnf PROOF.drat
// Prints "s VERIFIED" only if every added lemma is RUP (or RAT on its first
// literal) with respect to the original clauses plus all previously added
// lemmas, and the empty clause is derived (or the clause set becomes
// propositionally conflicting at the top level).
//
// Deletion lines ("d ...") are read and IGNORED.  This is sound: every check
// is then made against a superset of the clauses a deleting checker would use.
// For RUP this only adds implied clauses; for RAT it adds more resolvent
// obligations, so each accepted step still preserves satisfiability of the
// whole accumulated set.  It can only make checking slower or reject more.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <string>
#include <algorithm>

using namespace std;

static int nvars = 0;
static vector<vector<int>> db;            // clauses
static vector<vector<int>> watches;       // literal index -> clause ids
static vector<vector<int>> occ;           // literal index -> clause ids (for RAT)
static vector<signed char> val;           // var -> 0 / 1 / -1
static vector<int> trail;
static size_t qhead = 0;
static bool top_conflict = false;

static inline int li(int lit) { return lit > 0 ? 2 * lit : 2 * (-lit) + 1; }
static inline int value(int lit) {
    int v = val[abs(lit)];
    return lit > 0 ? v : -v;
}
static void grow(int var) {
    if (var <= nvars) return;
    nvars = var;
    val.resize(nvars + 1, 0);
    watches.resize(2 * nvars + 2);
    occ.resize(2 * nvars + 2);
}
static inline void assign(int lit) {
    val[abs(lit)] = lit > 0 ? 1 : -1;
    trail.push_back(lit);
}
// returns true on conflict
static bool propagate() {
    while (qhead < trail.size()) {
        int lit = trail[qhead++];
        int fl = -lit;                       // literal that became false
        vector<int>& ws = watches[li(fl)];
        size_t i = 0, j = 0;
        bool conflict = false;
        for (; i < ws.size(); ++i) {
            int cid = ws[i];
            vector<int>& c = db[cid];
            if (c[0] == fl) swap(c[0], c[1]);
            // c[1] == fl now
            if (value(c[0]) == 1) { ws[j++] = cid; continue; }
            bool moved = false;
            for (size_t k = 2; k < c.size(); ++k) {
                if (value(c[k]) != -1) {
                    swap(c[1], c[k]);
                    watches[li(c[1])].push_back(cid);
                    moved = true;
                    break;
                }
            }
            if (moved) continue;
            ws[j++] = cid;
            if (value(c[0]) == -1) {
                conflict = true;
                ++i;
                for (; i < ws.size(); ++i) ws[j++] = ws[i];
                break;
            }
            assign(c[0]);
        }
        ws.resize(j);
        if (conflict) return true;
    }
    return false;
}
static void backtrack(size_t sz) {
    while (trail.size() > sz) {
        val[abs(trail.back())] = 0;
        trail.pop_back();
    }
    qhead = sz;
}
// add clause permanently (already checked); maintains top-level propagation
static void add_clause(vector<int> c) {
    sort(c.begin(), c.end());
    c.erase(unique(c.begin(), c.end()), c.end());
    for (size_t k = 0; k + 1 < c.size(); ++k)
        if (c[k] == -c[k + 1]) return;      // tautology: harmless, skip
    for (int l : c) grow(abs(l));
    int cid = (int)db.size();
    for (int l : c) occ[li(l)].push_back(cid);
    if (c.empty()) { top_conflict = true; db.push_back(c); return; }
    // order: non-false literals first
    stable_partition(c.begin(), c.end(), [](int l) { return value(l) != -1; });
    db.push_back(c);
    vector<int>& d = db.back();
    if (d.size() == 1) {
        if (value(d[0]) == -1) top_conflict = true;
        else if (value(d[0]) == 0) { assign(d[0]); if (propagate()) top_conflict = true; }
        return;
    }
    watches[li(d[0])].push_back(cid);
    watches[li(d[1])].push_back(cid);
    if (value(d[0]) == -1) { top_conflict = true; return; }
    if (value(d[1]) == -1 && value(d[0]) == 0) {
        assign(d[0]);
        if (propagate()) top_conflict = true;
    }
}
// RUP check of clause c against the current database
static bool rup(const vector<int>& c) {
    if (top_conflict) return true;
    size_t sz = trail.size();
    bool ok = false;
    for (int l : c) {
        int v = value(l);
        if (v == 1) { ok = true; break; }
        if (v == 0) assign(-l);
    }
    if (!ok) ok = propagate();
    backtrack(sz);
    return ok;
}
static bool rat(const vector<int>& c) {
    if (c.empty()) return false;
    int p = c[0];
    vector<int> ids = occ[li(-p)];
    for (int cid : ids) {
        vector<int> r = c;
        for (int l : db[cid]) if (l != -p) r.push_back(l);
        // tautological resolvent is fine
        sort(r.begin(), r.end());
        bool taut = false;
        for (size_t k = 0; k + 1 < r.size(); ++k) if (r[k] == -r[k + 1]) taut = true;
        if (taut) continue;
        if (!rup(r)) return false;
    }
    return true;
}
static bool read_clause(FILE* f, vector<int>& c, bool& del, bool& eof) {
    c.clear(); del = false; eof = false;
    int ch;
    // skip whitespace / comments
    for (;;) {
        ch = fgetc(f);
        if (ch == EOF) { eof = true; return false; }
        if (ch == 'c' || ch == 'p') { while (ch != '\n' && ch != EOF) ch = fgetc(f); continue; }
        if (ch == 'd') { del = true; continue; }
        if (ch == ' ' || ch == '\n' || ch == '\r' || ch == '\t') continue;
        ungetc(ch, f);
        break;
    }
    int x;
    while (fscanf(f, "%d", &x) == 1) {
        if (x == 0) return true;
        c.push_back(x);
    }
    eof = true;
    return !c.empty();
}
int main(int argc, char** argv) {
    if (argc < 3) { fprintf(stderr, "usage: drat_check F.cnf P.drat\n"); return 2; }
    FILE* f = fopen(argv[1], "r");
    if (!f) { perror("cnf"); return 2; }
    vector<int> c; bool del, eof;
    long ncl = 0;
    while (true) {
        bool got = read_clause(f, c, del, eof);
        if (!got && eof) break;
        add_clause(c); ++ncl;
        if (eof) break;
    }
    fclose(f);
    fprintf(stderr, "c read %ld clauses, %d vars, top conflict %d\n", ncl, nvars, (int)top_conflict);
    FILE* p = fopen(argv[2], "r");
    if (!p) { perror("proof"); return 2; }
    long added = 0, dels = 0, rats = 0;
    bool empty_derived = top_conflict;
    while (!empty_derived) {
        bool got = read_clause(p, c, del, eof);
        if (!got && eof) break;
        if (del) { ++dels; if (eof) break; continue; }
        for (int l : c) grow(abs(l));
        if (!rup(c)) {
            if (!rat(c)) {
                printf("s NOT VERIFIED (lemma %ld fails RUP and RAT)\n", added + 1);
                return 1;
            }
            ++rats;
        }
        ++added;
        if (c.empty()) { empty_derived = true; break; }
        add_clause(c);
        if (top_conflict) { empty_derived = true; break; }
        if (eof) break;
    }
    fclose(p);
    fprintf(stderr, "c lemmas %ld (rat %ld), deletions ignored %ld\n", added, rats, dels);
    if (empty_derived || top_conflict || rup(vector<int>())) {
        printf("s VERIFIED\n");
        return 0;
    }
    printf("s NOT VERIFIED (no empty clause)\n");
    return 1;
}
