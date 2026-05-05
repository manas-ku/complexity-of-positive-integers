/*
 * l-complexity DP for all multiples of l up to N
 * Outputs: n complexity
 * Usage: l_complexity_dump.exe <l> <N> <output_file>
 *
 * Uses O(N/l * sqrt(N)/l) time - fast enough for N=500000, l=3
 */

#include <iostream>
#include <fstream>
#include <vector>
#include <algorithm>
#include <cmath>
#include <string>

int main(int argc, char* argv[]) {
    if (argc < 4) {
        std::cerr << "Usage: " << argv[0] << " <l> <N> <output_file>" << std::endl;
        return 1;
    }

    long long l = std::stoll(argv[1]);
    long long N = std::stoll(argv[2]);
    std::string outfile = argv[3];

    std::cerr << "Computing l=" << l << " complexity up to N=" << N << std::endl;

    const int INF = 1000000;
    std::vector<int> comp(N + 1, INF);
    comp[l] = 1;

    long long count = 0;
    for (long long n = l; n <= N; n += l) {
        if (n == l) continue;
        int best = INF;

        // Addition: n = a + b, a <= n/2
        for (long long a = l; a <= n / 2; a += l) {
            long long b = n - a;
            if (comp[a] < INF && comp[b] < INF) {
                int v = comp[a] + comp[b];
                if (v < best) best = v;
            }
        }

        // Multiplication: n = a * b, a <= sqrt(n)
        for (long long a = l; a * a <= n; a += l) {
            if (n % a == 0) {
                long long b = n / a;
                if (b % l == 0 && comp[a] < INF && comp[b] < INF) {
                    int v = comp[a] + comp[b];
                    if (v < best) best = v;
                }
            }
        }

        comp[n] = best;
        count++;
        if (count % 10000 == 0) {
            std::cerr << "  " << n << "/" << N << "\r";
        }
    }

    std::cerr << "\nDone! Writing to " << outfile << std::endl;

    std::ofstream out(outfile);
    for (long long n = l; n <= N; n += l) {
        if (comp[n] < INF) {
            out << n << " " << comp[n] << "\n";
        }
    }
    out.close();

    std::cerr << "Written." << std::endl;
    return 0;
}
