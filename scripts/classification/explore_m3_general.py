"""
Explore m+3 patterns for l=3,4,5 to identify general forms
"""

from collections import Counter


def compute_l_complexity(l, N):
    """Compute l-complexity for all multiples of l up to N using DP."""
    comp = {}
    comp[l] = 1
    for n in range(l, N + 1, l):
        if n == l:
            continue
        best = float('inf')
        # Addition
        for a in range(l, n, l):
            b = n - a
            if b >= l and a in comp and b in comp:
                best = min(best, comp[a] + comp[b])
        # Multiplication
        for a in range(l, int(n**0.5) + 1, l):
            if n % a == 0:
                b = n // a
                if b >= l and a in comp and b in comp:
                    best = min(best, comp[a] + comp[b])
        comp[n] = best
    return comp


def get_m(l, n):
    """Find m such that l^m < n <= l^(m+1)."""
    m = 0
    while l**(m + 1) < n:
        m += 1
    return m


def get_base_l_powers(l, n):
    """Get powers list in base-l representation (with repetition)."""
    powers = []
    power = 0
    temp = n
    while temp > 0:
        digit = temp % l
        for _ in range(digit):
            powers.append(power)
        temp //= l
        power += 1
    return sorted(powers, reverse=True)


def analyze_m3_for_l(l, N):
    print(f"\n{'='*70}")
    print(f"  l = {l},  N = {N}")
    print(f"{'='*70}")
    
    comp = compute_l_complexity(l, N)
    
    # Collect all m+3 values
    m3_values = []
    for n in range(l, N + 1, l):
        m = get_m(l, n)
        if comp.get(n, float('inf')) == m + 3:
            powers = get_base_l_powers(l, n)
            m3_values.append((n, m, powers))
    
    print(f"\n  Found {len(m3_values)} values with ||n||_l = m+3")
    
    if len(m3_values) == 0:
        print("  (None found - N too small)")
        return
    
    # Analyze patterns
    print(f"\n  Pattern Analysis:")
    
    # Group by number of terms
    by_terms = Counter()
    has_l_count = 0  # Has l^1 in representation
    has_1_count = 0  # Has l^0 in representation
    has_repeat = 0   # Has repeated powers
    
    for n, m, powers in m3_values:
        by_terms[len(powers)] += 1
        if 1 in powers:
            has_l_count += 1
        if 0 in powers:
            has_1_count += 1
        if len(powers) != len(set(powers)):
            has_repeat += 1
    
    print(f"    By number of terms:")
    for k in sorted(by_terms.keys()):
        pct = 100 * by_terms[k] / len(m3_values)
        print(f"      {k}-term: {by_terms[k]:4d} ({pct:5.1f}%)")
    
    print(f"\n    Special properties:")
    print(f"      Has l^1: {has_l_count:4d} ({100*has_l_count/len(m3_values):5.1f}%)")
    print(f"      Has l^0: {has_1_count:4d} ({100*has_1_count/len(m3_values):5.1f}%)")
    print(f"      Repeated powers: {has_repeat:4d} ({100*has_repeat/len(m3_values):5.1f}%)")
    
    # Show examples
    print(f"\n  First 10 examples:")
    for i, (n, m, powers) in enumerate(m3_values[:10]):
        unique = len(set(powers))
        repeat_marker = " (REPEAT)" if len(powers) != unique else ""
        power_str = '+'.join([f'l^{p}' for p in powers])
        print(f"    {i+1:2d}. n={n:5d}, m={m}, {len(powers)}-term, {unique}-distinct: {power_str}{repeat_marker}")
    
    # Try to categorize like l=2
    print(f"\n  Attempting l=2-style categorization:")
    
    # Direct sums (no l^1, no l^0)
    direct_4 = sum(1 for n, m, p in m3_values if len(p) == 4 and 1 not in p and 0 not in p)
    direct_5 = sum(1 for n, m, p in m3_values if len(p) == 5 and 1 not in p and 0 not in p)
    direct_6p = sum(1 for n, m, p in m3_values if len(p) >= 6 and 1 not in p and 0 not in p)
    
    # Adding l (has l^1, no l^0)
    add_l_3 = sum(1 for n, m, p in m3_values if 1 in p and 0 not in p and len([x for x in p if x != 1]) == 3)
    add_l_4 = sum(1 for n, m, p in m3_values if 1 in p and 0 not in p and len([x for x in p if x != 1]) == 4)
    
    print(f"    4-term direct:   {direct_4:4d} ({100*direct_4/len(m3_values):5.1f}%)")
    print(f"    5-term direct:   {direct_5:4d} ({100*direct_5/len(m3_values):5.1f}%)")
    print(f"    6+ term direct:  {direct_6p:4d} ({100*direct_6p/len(m3_values):5.1f}%)")
    print(f"    l + 3-term:      {add_l_3:4d} ({100*add_l_3/len(m3_values):5.1f}%)")
    print(f"    l + 4-term:      {add_l_4:4d} ({100*add_l_4/len(m3_values):5.1f}%)")
    
    covered = direct_4 + direct_5 + direct_6p + add_l_3 + add_l_4
    print(f"    TOTAL COVERED:   {covered:4d} ({100*covered/len(m3_values):5.1f}%)")


print("="*70)
print("EXPLORING m+3 PATTERNS FOR l=3,4,5")
print("="*70)

for l in [3, 4, 5]:
    analyze_m3_for_l(l, N=3000)

print(f"\n{'='*70}")
print("EXPLORATION COMPLETE")
print(f"{'='*70}")
