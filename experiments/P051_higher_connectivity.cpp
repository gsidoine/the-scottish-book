// Exact finite verification, not an unrestricted proof.
// g++ -O3 -std=c++17 P051_higher_connectivity.cpp -o verify
// ./verify 3 16; ./verify 4 14
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>
using Mask = std::uint64_t;
using std::vector;
int k, Q, a, m, n;
long long checked = 0;
vector<int> D;
vector<Mask> adj;
Mask bit(int i) { return Mask(1) << i; }
int first(Mask x) { return __builtin_ctzll(x); }
Mask reach(Mask allowed) {
    if (!allowed) return 0;
    Mask seen = bit(first(allowed)), frontier = seen;
    while (frontier) {
        Mask next = 0;
        while (frontier) {
            int v = first(frontier);
            frontier &= frontier - 1;
            next |= adj[v];
        }
        frontier = next & allowed & ~seen;
        seen |= frontier;
    }
    return seen;
}
void print_vertex(int v) {
    if (v <= m) std::cerr << " A" << v;
    else std::cerr << " B" << v-m-1;
}
[[noreturn]] void fail(const char* why, Mask removed = 0) {
    std::cerr << "FAIL: " << why << "; k=" << k << ", Q=" << Q
              << ", m=" << m << ", D=";
    for (int d : D) std::cerr << ' ' << d;
    std::cerr << "; removed:";
    while (removed) { print_vertex(first(removed)); removed &= removed-1; }
    std::cerr << '\n';
    throw std::runtime_error(why);
}
// Components have at least k+1 vertices. Testing exactly k-1 deletions
// suffices: any smaller separating set extends to that size while
// preserving one vertex from each of two separated components.
void check_deletions(Mask component, Mask choices, Mask removed, int left) {
    if (!left) {
        Mask remaining = component & ~removed;
        if (reach(remaining) != remaining) fail("vertex cut", removed);
        return;
    }
    while (__builtin_popcountll(choices) >= left) {
        Mask v = bit(first(choices));
        choices ^= v;
        check_deletions(component, choices, removed | v, left-1);
    }
}
void check_palette() {
    n = 2*m+1;
    if (n > 63) throw std::runtime_error("graph exceeds bit-mask capacity");
    adj.assign(n, 0);
    for (int i = 0; i <= m; ++i) for (int d : D) {
        int j = i+d;
        if (0 <= j && j < m) {
            adj[i] |= bit(m+1+j);
            adj[m+1+j] |= bit(i);
        }
    }
    for (Mask neighbors : adj)
        if (__builtin_popcountll(neighbors) < k) fail("degree below k");
    int h = 0;
    for (int d : D) h = std::gcd(h, d-D.front());
    vector<Mask> classes(h,0);
    for (int i=0; i<=m; ++i) classes[i%h] |= bit(i);
    for (int j=0; j<m; ++j) classes[(j-D.front())%h] |= bit(m+1+j);
    for (Mask c : classes) {
        if (__builtin_popcountll(c) <= k) fail("residue class too small");
        if (reach(c) != c) fail("residue class disconnected");
        for (Mask v=c; v; v&=v-1)
            if (adj[first(v)] & ~c) fail("edge between residue classes");
        check_deletions(c,c,0,k-1);
    }
    ++checked;
}
// Enumerate palettes with exactly k negative and k nonnegative offsets.
void enumerate(int x, int neg, int pos) {
    int b = Q-a;
    if (x == b) {
        if (neg == k && pos == k-1) {
            D.push_back(b); check_palette(); D.pop_back();
        }
        return;
    }
    if ((x<0 && neg<k) || (x>=0 && pos<k-1)) {
        D.push_back(x);
        enumerate(x+1,neg+(x<0),pos+(x>=0));
        D.pop_back();
    }
    enumerate(x+1,neg,pos);
}
int main(int argc, char** argv) {
    if (argc < 3) return 2;
    k=std::stoi(argv[1]); int maxQ=std::stoi(argv[2]);
    bool old=argc>3 && std::string(argv[3])=="old";
    if(k<2 || maxQ<2*k-1) return 2;
    for(Q=2*k-1; Q<=maxQ; ++Q) {
        m=old?Q-1:Q-k+1;
        for(a=k; a<=Q-k+1; ++a) {
            D={-a}; enumerate(-a+1,1,0);
        }
        std::cout << "Q=" << Q << ", cumulative palettes=" << checked << '\n';
    }
    std::cout << "PASS " << checked << " palettes\n";
}
