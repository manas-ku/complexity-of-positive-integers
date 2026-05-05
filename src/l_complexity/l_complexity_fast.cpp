/*
 * l-complexity for all multiples of l up to N
 * Uses He's O(N/l * log^2(N/l)) divide-and-conquer with sieve factorization
 *
 * Key idea: remap multiples of l -> integers 1..M where M = N/l
 * So f_l(k*l) = g(k) where g uses the same add/mul structure but
 * multiplication k*j means (k*l)*(j*l)/l isn't right...
 *
 * Actually simpler: work directly on multiples of l.
 * Addition: n = a+b, both multiples of l. Index by n/l.
 * Multiplication: n = a*b, both multiples of l.
 *   a=i*l, b=j*l => n = i*j*l^2. Only valid if i*j*l^2 <= N and i*j*l is a multiple of l (always).
 *   But n must be a multiple of l, and a*b = i*j*l^2 is always a multiple of l^2, which is also multiple of l. OK.
 *   But wait: a*b = (i*l)*(j*l) = i*j*l^2. Index = n/l = i*j*l.
 *   So mul(i,j) gives index i*j*l, not i*j. This breaks the convolution structure.
 *
 * Better approach: use the sieve for factorization, and D&C for addition only.
 * For multiplication use the sieve directly (O(M log M) total).
 *
 * This gives O(M log^2 M) for additions (D&C convolution) + O(M log M) for multiplications.
 * Total: O(M log^2 M) where M = N/l.
 *
 * Usage: l_complexity_fast.exe <l> <N> <output_file>
 */

#include <iostream>
#include <fstream>
#include <vector>
#include <algorithm>
#include <string>
#include <chrono>
#include <climits>

static const int INF = 100000;

// g[k] = l-complexity of k*l, for k=1..M
// M = N/l
static std::vector<int> g;
static long long L, M;

// Sieve: divisors_of[k] = list of divisors d of k with 1 <= d <= k
static std::vector<std::vector<int>> divisors_of;

void build_sieve(long long M) {
    divisors_of.assign(M + 1, {});
    for (long long d = 1; d <= M; d++) {
        for (long long k = d; k <= M; k += d) {
            divisors_of[k].push_back((int)d);
        }
    }
}

// D&C: for each i in [ql, qr], update g[i] using additions g[i] = g[j]+g[i-j]
// where j comes from [pl, pr] (already computed)
void update_additions(long long pl, long long pr, long long ql, long long qr) {
    for (long long i = ql; i <= qr; i++) {
        // j in [pl, pr], k = i-j must be in [1, i-1] and k<=M
        long long jlo = std::max(pl, i - (long long)(g.size()-1));
        long long jhi = std::min(pr, i - 1);
        for (long long j = jlo; j <= jhi; j++) {
            long long k = i - j;
            if (k >= 1 && k <= M && g[j] < INF && g[k] < INF) {
                int v = g[j] + g[k];
                if (v < g[i]) g[i] = v;
            }
        }
    }
}

// Apply multiplications for all i in [l_idx, r_idx]
void apply_multiplications(long long l_idx, long long r_idx) {
    for (long long i = l_idx; i <= r_idx; i++) {
        // i*l = a*b where a=da*l, b=db*l => i*l = da*db*l^2 => i = da*db*l
        // divisors of i that are multiples of L... wait, let's think again.
        // n = i*L. n = a*b = (da*L)*(db*L) = da*db*L^2
        // So i*L = da*db*L^2 => i = da*db*L
        // So we need pairs (da,db) with da*db*L = i, da<=db
        // i.e. da*db = i/L, only if L divides i
        if (i % L == 0) {
            long long q = i / L; // da*db = q
            // iterate over divisors of q
            for (int da : divisors_of[q]) {
                long long db = q / da;
                if (da > db) break;
                // check da*L and db*L are valid indices
                if (da >= 1 && db >= 1 && da <= M && db <= M) {
                    if (g[da] < INF && g[db] < INF) {
                        int v = g[da] + g[db];
                        if (v < g[i]) g[i] = v;
                    }
                }
            }
        }
    }
}

// D&C algorithm
void solve(long long l_idx, long long r_idx) {
    if (l_idx > r_idx) return;

    if (l_idx == r_idx) {
        // Apply multiplications for this single element
        apply_multiplications(l_idx, r_idx);
        return;
    }

    long long mid = (l_idx + r_idx) / 2;

    // Compute left half
    solve(l_idx, mid);

    // Update right half using additions from left half
    update_additions(l_idx, mid, mid + 1, r_idx);

    // Compute right half
    solve(mid + 1, r_idx);
}

int main(int argc, char* argv[]) {
    if (argc < 4) {
        std::cerr << "Usage: " << argv[0] << " <l> <N> <output_file>" << std::endl;
        return 1;
    }

    L = std::stoll(argv[1]);
    long long N = std::stoll(argv[2]);
    std::string outfile = argv[3];
    M = N / L;

    auto t0 = std::chrono::high_resolution_clock::now();
    std::cerr << "l=" << L << " N=" << N << " M=" << M << std::endl;

    // Build sieve of divisors for 1..M
    std::cerr << "Building sieve..." << std::endl;
    build_sieve(M);

    // Initialize g[1..M] = INF, g[1] = 1 (since 1*l = l, ||l||_l = 1)
    g.assign(M + 1, INF);
    g[0] = INF;
    if (M >= 1) g[1] = 1;

    std::cerr << "Running D&C..." << std::endl;
    solve(1, M);

    auto t1 = std::chrono::high_resolution_clock::now();
    auto ms = std::chrono::duration_cast<std::chrono::milliseconds>(t1 - t0).count();
    std::cerr << "Done in " << ms << " ms. Writing..." << std::endl;

    std::ofstream out(outfile);
    for (long long k = 1; k <= M; k++) {
        if (g[k] < INF) {
            out << (k * L) << " " << g[k] << "\n";
        }
    }
    out.close();

    std::cerr << "Written to " << outfile << std::endl;
    return 0;
}
