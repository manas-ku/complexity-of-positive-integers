// All-targets integer complexity algorithm (fast forward DP)
// Based on: Qizheng He, "Improved Algorithms for Integer Complexity", arXiv:2308.10301
// Reference: https://github.com/hqztrue/integer_complexity (calc_all in integer_complexity_single.cpp)
//
// Key optimizations over naive DP:
//   1. Multiplication via forward push: O(N log N) total
//   2. Addition pruned by g-function: g(k) = max value achievable with complexity k
//      Inner loop is tiny because g(k) grows exponentially
//
// Usage: integer_complexity_all.exe <N> [output_file]

#include <bits/stdc++.h>
using namespace std;
typedef unsigned char uchar;
typedef unsigned int uint;

const uint inf = 127;
uchar *a;
uint g[inf + 1];

// g(k) = max value achievable with complexity k, using greedy 3s then 2s
uint calc_g(uchar n) {
    uint res = 1;
    while (n >= 5 || n == 3) res *= 3, n -= 3;
    return res << n / 2;
}

void calc(uint n) {
    a = (uchar *)malloc(n + 1);
    a[1] = 1;
    for (uint i = 2; i <= n; ++i) a[i] = inf;
    for (uchar i = 0; i <= inf; ++i) g[i] = calc_g(i);

    for (uint i = 2; i <= n; ++i) {
        // Addition: trivial upper bound f(i) <= f(i-1) + 1
        if (a[i - 1] + 1 < a[i]) a[i] = a[i - 1] + 1;

        // Addition: pruned by g-function
        // Find min k such that g(k) + g(t-k) < i (no valid split exists)
        // Then only check j in [6, g(k)] since larger j can't improve
        uchar t = a[i - 1], k = 1;
        while (g[k] + g[t - k] >= i && k < t / 2) ++k;
        for (uint j = 6, limit = g[k]; j <= limit; ++j)
            if (a[j] + a[i - j] < a[i]) a[i] = a[j] + a[i - j];

        // Multiplication: forward push f(i)+f(j) -> f(i*j)
        // Total work across all i: sum(N/i) = O(N log N)
        for (uint j = 2, ij = i * 2; j <= i && ij <= n; ++j, ij += i)
            if (a[i] + a[j] < a[ij]) a[ij] = a[i] + a[j];
    }
}

int main(int argc, char *argv[]) {
    uint n = 100000;
    if (argc > 1) n = atoi(argv[1]);

    int t1 = clock();
    calc(n);
    fprintf(stderr, "Computed f(1..%d) in %d ms\n", n, (int)(clock() - t1));

    if (argc > 2) {
        FILE *fp = fopen(argv[2], "w");
        for (uint i = 1; i <= n; ++i) fprintf(fp, "%d %d\n", i, a[i]);
        fclose(fp);
        fprintf(stderr, "Written to %s\n", argv[2]);
    } else {
        for (uint i = 1; i <= min(n, 100u); ++i) printf("f(%d) = %d\n", i, (int)a[i]);
        if (n > 100) printf("... (use output_file argument to save all)\n");
    }
    free(a);
    return 0;
}
