// All-targets l-complexity algorithm (fast forward DP)
// Adapted from: Qizheng He, "Improved Algorithms for Integer Complexity", arXiv:2308.10301
// Extended to l-complexity: ||n||_l for multiples of l
//
// Key idea: work with indices k where n = k*l.
//   Addition:       g[k] = min(g[j] + g[k-j])  (same as 1-complexity on indices)
//   Multiplication: (k*l)*(j*l) = k*j*l^2, target index = k*j*l
//                   So forward push g[k]+g[j] -> g[k*j*l]
//
// Pruning: max index achievable with complexity c is l^(c-1)
//          (by repeated multiplication: l, l^2, l^3, ...)
//
// Usage: l_complexity_all.exe <l> <N> [output_file]
// Computes g(1)..g(M) where M=N/l, g(k) = ||k*l||_l

#include <bits/stdc++.h>
using namespace std;
typedef unsigned char uchar;
typedef unsigned int uint;
typedef unsigned long long ull;

const uint inf = 127;
uchar *a;       // a[k] = l-complexity of k*l
uint *gl;       // gl[c] = max index achievable with complexity c in l-complexity
int gl_size;

// Max index with complexity c in l-complexity = l^(c-1)
void calc_gl(int ell, int maxc, uint M) {
    gl = new uint[maxc + 1];
    gl[0] = 0;
    gl[1] = 1;  // complexity 1 -> value l -> index 1
    for (int c = 2; c <= maxc; ++c) {
        if (gl[c - 1] > M / ell + 1) {
            gl[c] = M + 1; // cap at M+1 to avoid overflow
        } else {
            gl[c] = gl[c - 1] * ell;
            if (gl[c] > M + 1) gl[c] = M + 1;
        }
    }
    gl_size = maxc;
}

void calc(uint ell, uint M) {
    a = (uchar *)malloc((size_t)(M + 1));
    a[1] = 1;
    for (uint i = 2; i <= M; ++i) a[i] = inf;

    // Precompute g_l table (max index with complexity c)
    calc_gl(ell, inf, M);

    for (uint i = 2; i <= M; ++i) {
        // Addition: trivial upper bound g[i] <= g[i-1] + 1
        if (a[i - 1] + 1 < a[i]) a[i] = a[i - 1] + 1;

        // Addition: pruned by g_l function
        // Find min k such that gl[k] + gl[t-k] < i
        uchar t = a[i - 1];
        if (t >= 2) {
            uchar k = 1;
            while (k < t / 2 && gl[k] + gl[t - k] >= i) ++k;
            uint limit = gl[k];
            if (limit > i - 1) limit = i - 1;
            for (uint j = 2; j <= limit; ++j)
                if (a[j] + a[i - j] < a[i]) a[i] = a[j] + a[i - j];
        }

        // Multiplication: forward push g[i]+g[j] -> g[i*j*l]
        // (i*l)*(j*l) = i*j*l^2, index = i*j*l
        for (uint j = 1; j <= i; ++j) {
            ull target = (ull)i * j * ell;
            if (target > M) break;
            if (a[i] + a[j] < a[(uint)target])
                a[(uint)target] = a[i] + a[j];
        }
    }
}

int main(int argc, char *argv[]) {
    if (argc < 3) {
        fprintf(stderr, "Usage: %s <l> <N> [output_file]\n", argv[0]);
        return 1;
    }
    uint ell = atoi(argv[1]);
    uint N = atoi(argv[2]);
    uint M = N / ell;

    fprintf(stderr, "l=%d N=%d M=%d\n", ell, N, M);

    int t1 = clock();
    calc(ell, M);
    fprintf(stderr, "Computed in %d ms\n", (int)(clock() - t1));

    if (argc > 3) {
        FILE *fp = fopen(argv[3], "w");
        for (uint k = 1; k <= M; ++k)
            if (a[k] < inf) fprintf(fp, "%d %d\n", k * ell, a[k]);
        fclose(fp);
        fprintf(stderr, "Written to %s\n", argv[3]);
    } else {
        for (uint k = 1; k <= min(M, 100u); ++k)
            printf("||%d||_%d = %d\n", k * ell, ell, (int)a[k]);
        if (M > 100) printf("... (use output_file argument to save all)\n");
    }
    free(a);
    delete[] gl;
    return 0;
}
