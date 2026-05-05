"""
Find the ta bound for the asymmetric multiplicative case of the m+2 converse proof.

FAST approach: enumerate all m+1 forms a = l^(ma-1) + l^ta directly,
then for each such a, iterate over multiples a*b that are m+2 numbers.
Check if b < l^(mb-1) (asymmetric case). Record gap = ma - ta.
"""

import math
from collections import defaultdict, Counter

def load_dump(filename):
    comp = {}
    with open(filename) as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) == 2:
                comp[int(parts[0])] = int(parts[1])
    return comp

def m_of(l, n):
    if n <= 0: return -1
    m = 0
    while l ** (m + 1) < n: m += 1
    return m

def base_l_repr(l, n):
    result = []
    p = 0
    while n > 0:
        d = n % l
        if d > 0: result.append((p, d))
        n //= l; p += 1
    return list(reversed(result))

def analyze_l(l, dump_file, maxn=20000):
    print(f"\n{'='*70}")
    print(f"  l = {l}")
    print(f"{'='*70}")
    
    comp = {n: v for n, v in load_dump(dump_file).items() if n <= maxn}
    N = max(comp.keys())
    print(f"  Loaded {len(comp)} values, max N = {N}")
    
    # Build list of m+1 forms: a = l^(ma-1) + l^ta, 1 <= ta < ma-1
    # These have comp[a] = ma
    m1_forms = []  # (a, ma, ta)
    max_ma = int(math.log(N) / math.log(l)) + 2
    for ma in range(3, max_ma + 1):
        for ta in range(1, ma - 1):
            a = l ** (ma - 1) + l ** ta
            if a <= N and a in comp and comp[a] == ma:
                m1_forms.append((a, ma, ta))
    
    print(f"  Found {len(m1_forms)} m+1 forms (a = l^(ma-1) + l^ta)")
    
    gap_counts = Counter()
    gap_examples = defaultdict(list)
    asym_found = 0
    seen_n = set()
    
    for a, ma, ta in m1_forms:
        # Iterate over b such that n = a*b is in range and has comp m+2
        # b must be a multiple of l, b >= l
        for b in range(l, N // a + 1, l):
            n = a * b
            if n > N or n not in comp:
                continue
            
            mb = comp[b]
            m = m_of(l, n)
            
            # Check: comp[n] = m+2, comp[a]+comp[b] = m+2
            if comp[n] != m + 2:
                continue
            if ma + mb != m + 2:
                continue
            
            # b must NOT be a pure power of l
            bp = b
            while bp % l == 0: bp //= l
            if bp == 1:
                continue  # b is pure power
            
            # ASYMMETRIC check: b < l^(mb-1)
            b_threshold = l ** (mb - 1)
            if b >= b_threshold:
                continue
            
            gap = ma - ta
            gap_counts[gap] += 1
            asym_found += 1
            
            if len(gap_examples[gap]) < 4:
                gap_examples[gap].append({
                    'n': n, 'm': m,
                    'a': a, 'ma': ma, 'ta': ta,
                    'b': b, 'mb': mb,
                    'b_repr': base_l_repr(l, b),
                    'n_repr': base_l_repr(l, n)
                })
    
    # Count total m+2
    total_m2 = sum(1 for n, c in comp.items() if c == m_of(l, n) + 2)
    
    print(f"\n  Total m+2 numbers: {total_m2}")
    print(f"  Asymmetric decompositions found: {asym_found}")
    
    if not gap_counts:
        print(f"  *** NO asymmetric cases found! Subcase 2b NEVER occurs for l={l}. ***")
        return
    
    print(f"\n  Gap distribution (ma - ta):")
    max_gap = max(gap_counts.keys())
    for gap in sorted(gap_counts.keys()):
        cnt = gap_counts[gap]
        print(f"    ma - ta = {gap}: {cnt} occurrences")
        for ex in gap_examples[gap]:
            print(f"      n={ex['n']} (m={ex['m']}), a={ex['a']} (ma={ex['ma']}, ta={ex['ta']}), "
                  f"b={ex['b']} (mb={ex['mb']}), b_base{l}={ex['b_repr']}, n_base{l}={ex['n_repr']}")
    
    print(f"\n  *** MAX gap: ma - ta = {max_gap} ***")
    print(f"  => For l={l}, bound: ta >= ma - {max_gap}")

if __name__ == '__main__':
    MAXN = 20000
    for l, fname in [(2, 'data/dumps/fast_l2.txt'),
                     (3, 'data/dumps/fast_l3.txt'),
                     (4, 'data/dumps/fast_l4.txt'),
                     (5, 'data/dumps/fast_l5.txt')]:
        analyze_l(l, fname, MAXN)
