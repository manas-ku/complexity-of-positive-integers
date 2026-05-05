// Single-target integer complexity algorithm
// Based on: Qizheng He, "Improved Algorithms for Integer Complexity", arXiv:2308.10301
// Reference: https://github.com/hqztrue/integer_complexity
//
// Usage: integer_complexity_single.exe <n> [n0]
// Computes f(n) for a single target n
// n0 = precomputation limit (default 1e8, reduce if memory constrained)

#include <bits/stdc++.h>
using namespace std;
typedef unsigned char uchar;
typedef unsigned long long ull;
typedef unsigned int uint;

const uint inf = 127, L = 30;
uchar *a;       // a[i] = f(i) for i <= n0
uint g_table[inf + 1]; // g_table[k] = max value achievable with complexity k
int p[6100000], p1; // primes up to sqrt(max n)
int n0;             // precomputation limit

// Sieve of primes
int get_prime(int p[], int n) {
    int len = 0, *f = new int[n + 1];
    memset(f + 1, 0, sizeof(int) * n);
    for (int i = 2; i <= n; ++i) {
        if (!f[i]) f[i] = p[++len] = i;
        for (int j = 1; j <= len && p[j] <= f[i] && (ull)i * p[j] <= (uint)n; ++j)
            f[i * p[j]] = p[j];
    }
    delete[] f;
    return len;
}

// Max value achievable with complexity k: uses 3s and 2s greedily
uint calc_g(uchar n) {
    uint res = 1;
    while (n >= 5 || n == 3) res *= 3, n -= 3;
    return res << n / 2;
}

// All-targets DP for small values (forward push style)
void calc_all(uint n) {
    a = (uchar *)malloc(n + 1);
    a[1] = 1;
    for (uint i = 2; i <= n; ++i) a[i] = inf;
    for (uchar i = 0; i <= inf; ++i) g_table[i] = calc_g(i);

    for (uint i = 2; i <= n; ++i) {
        // Addition: f(i) <= f(i-1) + 1
        if (a[i - 1] + 1 < a[i]) a[i] = a[i - 1] + 1;

        // Addition: only check j where g(j)+g(f(i)-j) could produce i
        uchar t = a[i - 1], k = 1;
        while (g_table[k] + g_table[t - k] >= i && k < t / 2) ++k;
        for (uint j = 6, limit = g_table[k]; j <= limit; ++j)
            if (a[j] + a[i - j] < a[i]) a[i] = a[j] + a[i - j];

        // Multiplication: push f(i)+f(j) to f(i*j) for all valid j
        for (uint j = 2, ij = i * 2; j <= i && ij <= n; ++j, ij += i)
            if (a[i] + a[j] < a[ij]) a[ij] = a[i] + a[j];
    }
}

// Get all divisors from prime factorization
const vector<ull> &get_factors(const vector<pair<uint, int>> &pf) {
    static vector<ull> res;
    res.clear();
    res.push_back(1);
    for (int i = 0; i < (int)pf.size(); ++i) {
        int n = res.size(), t = pf[i].second;
        uint p0 = pf[i].first;
        for (ull m = p0; t; --t, m *= p0)
            for (int j = 0; j < n; ++j) res.push_back(res[j] * m);
    }
    return res;
}

uchar f[50000001][L]; // f[i][j] stores complexity of (n/i - j)

// Single-target computation
uchar calc_single(ull n) {
    if (n <= (ull)n0) return a[n];

    memset(f, 0x7f, sizeof(f));
    vector<pair<uint, int>> factors[L];

    for (int i = n / n0; i >= 1; --i) {
        uchar *f0 = f[i];
        ull cur = n / i;
        int s = (int)sqrt((double)cur);
        int pend = upper_bound(p, p + p1, s) - p;

        for (int j = 0; j < L; ++j) factors[j].clear();

        // Trial division to get prime factorizations for cur, cur-1, ..., cur-L+1
        for (int j = 1; j < pend; ++j) {
            uint p0 = p[j];
            if (cur % p0 >= (ull)L) continue;
            for (ull t = cur / p0 * p0; cur - t < L; t -= p0) {
                ull x = t;
                int cnt = 0;
                while (x % p0 == 0) x /= p0, ++cnt;
                factors[cur - t].emplace_back(p0, cnt);
            }
        }

        // Multiplication: for each number in window [cur-L+1, cur],
        // try all factorizations k * r = t
        for (int j = L - 1; j >= 0; --j) {
            ull t = cur - j;
            const vector<ull> &g = get_factors(factors[j]);
            for (auto &k : g) {
                if (k <= t / k) {
                    ull r = t / k;
                    uchar v = a[k]; // k <= sqrt(t) <= n0, so a[k] is valid
                    if (r <= (ull)n0)
                        v += a[r];
                    else {
                        int id = n / r, len = n / id - r;
                        if (len >= L) continue;
                        v += f[id][len];
                    }
                    if (v < f0[j]) f0[j] = v;
                }
            }
        }

        // Addition: within the window, f(cur-j) = min(f(cur-k) + a[k-j])
        for (int j = L - 1; j >= 0; --j)
            for (int k = L - 1; k > j; --k)
                if (f0[k] + a[k - j] < f0[j]) f0[j] = f0[k] + a[k - j];
    }

    return f[1][0];
}

int main(int argc, char *argv[]) {
    ull n = 1LL << 30;
    n0 = 1e8;

    if (argc > 1) n = strtoull(argv[1], NULL, 10);
    if (argc > 2) n0 = atoi(argv[2]);

    fprintf(stderr, "Target: %llu, precomputation limit: %d\n", n, n0);

    int t1 = clock();
    calc_all(n0);
    fprintf(stderr, "Precomputation done in %d ms\n", (int)(clock() - t1));

    p1 = get_prime(p, (int)sqrt((double)(1LL << 52)));
    fprintf(stderr, "Prime sieve done in %d ms\n", (int)(clock() - t1));

    uchar result = calc_single(n);
    printf("f(%llu) = %d\n", n, (int)result);
    fprintf(stderr, "Total time: %d ms\n", (int)(clock() - t1));

    return 0;
}
