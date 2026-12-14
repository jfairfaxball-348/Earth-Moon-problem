// Necessary conditions for 10-critical graphs of order 12..15 with at most
// 6n-10 edges. Enumerate their small complement cores. No graph library.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
using namespace std;
#ifdef NDEBUG
#error Assertions must be enabled
#endif
using Mask = unsigned;
constexpr int Max = 11;
int p, s, minimumEdges, degreeSeq[Max], remaining[Max];
Mask row[Max], universe;
uint64_t trials, candidates;
ofstream out("cores.txt");

bool matching(Mask a) {
    if (!a) return true;
    int v=__builtin_ctz(a);
    a &= a-1;
    for (Mask b=a&row[v]; b; b&=b-1)
        if (matching(a^(b&-b))) return true;
    return false;
}
// A triangle and p-1 disjoint pairs in the complement would already
// give a 9-colouring of F after adding the singleton vertices.
bool quickCover() {
    for (int i=0;i<s;i++) {
        for (Mask b=row[i] & ~((2u<<i)-1); b; b&=b-1) {
            int j=__builtin_ctz(b);
            for (Mask c=(b&(b-1)) & row[j]; c; c&=c-1) {
                if (matching(universe^(1u<<i)^(1u<<j)^(c&-c))) return true;
            }
        }
    }
    return false;
}
// Exact minimum clique partition of the complement on mask a.
int memo[1<<Max];
int cover(Mask a) {
    if (!a) return 0;
    int &value=memo[a];
    if (value) return value;
    int v=__builtin_ctz(a);
    Mask rest=a&(a-1), choices=row[v]&rest;
    value=1+cover(rest);
    for (Mask b=choices; b; b=(b-1)&choices) {
        bool clique=true;
        for (Mask r=b; r; r&=r-1) {
            int j=__builtin_ctz(r);
            if ((row[j]&b)!=(b^(1u<<j))) {clique=false;break;}
        }
        if (clique) value=min(value,1+cover(rest^b));
    }
    return value;
}
void check() {
    ++trials;
    if (quickCover()) return;
    fill(memo,memo+(1<<s),0);
    if (cover(universe)!=p+1) return;
    for (int i=0;i<s;i++)
        if (cover(universe^(1u<<i))>p) return;
    for (int i=0;i<s;i++) for (int j=i+1;j<s;j++) {
        if (row[i]&(1u<<j)) continue;
        row[i]|=1u<<j; row[j]|=1u<<i;
        fill(memo,memo+(1<<s),0);
        int result=cover(universe);
        row[i]^=1u<<j; row[j]^=1u<<i;
        if (result>p) return;
    }
    ++candidates;
    out << p;
    for (int i=0;i<s;i++) out << ' ' << row[i];
    out << '\n';
}
void generate(int i) {
    if (i==s) {check();return;}
    // Later vertices with identical degree and identical neighbours
    // among processed vertices can be permuted. In each such group,
    // choose an initial segment to be neighbours of vertex i.
    Mask eligible=0, forced=0;
    Mask before[Max]={};
    for (int j=i+1;j<s;j++) {
        if (remaining[j]>s-i-1) return;
        if (remaining[j]>0) eligible|=1u<<j;
        if (remaining[j]==s-i-1) forced|=1u<<j;
        for (int k=i+1;k<j;k++)
            if (degreeSeq[k]==degreeSeq[j] && row[k]==row[j])
                before[j]|=1u<<k;
    }
    if (__builtin_popcount(eligible)<remaining[i]) return;
    for (Mask b=eligible;;b=(b-1)&eligible) {
        if (__builtin_popcount(b)==remaining[i] && (b&forced)==forced) {
            bool canonical=true;
            for (Mask r=b;r;r&=r-1)
                if (before[__builtin_ctz(r)]&~b) {canonical=false;break;}
            if (canonical) {
                row[i]|=b;
                for (Mask r=b;r;r&=r-1) {
                    int j=__builtin_ctz(r);
                    --remaining[j]; row[j]|=1u<<i;
                }
                generate(i+1);
                for (Mask r=b;r;r&=r-1) {
                    int j=__builtin_ctz(r);
                    ++remaining[j]; row[j]^=1u<<i;
                }
                row[i]^=b;
            }
        }
        if (!b) break;
    }
}
void degrees(int i,int floor,int sum) {
    if (sum+(s-i)*p < 2*minimumEdges) return;
    if (i==s) {
        if (sum%2==0) {
            copy(degreeSeq,degreeSeq+s,remaining);
            generate(0);
        }
        return;
    }
    for (int d=floor;d<=p;d++) {
        degreeSeq[i]=d;
        degrees(i+1,d,sum+d);
    }
}
int main() {
    for (p=2;p<=5;p++) {
        int n=10+p;
        s=2*p+1; universe=(1u<<s)-1;
        minimumEdges=n*(n-1)/2-(6*n-10);
        trials=candidates=0;
        degrees(0,0,0);
        cout << "Order " << n << "   enumerated " << trials
             << "   retained " << candidates << endl;
    }
    out.close();
    assert(out);
}
