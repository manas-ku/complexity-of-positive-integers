"""
Complete m+3 verification for l=2,3,4,5
Includes both distinct-power forms and repeated-power forms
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
        for a in range(l, n, l):
            b = n - a
            if b >= l and a in comp and b in comp:
                best = min(best, comp[a] + comp[b])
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


def classify_m3(l, n, powers, m):
    """
    Classify m+3 forms for general l.
    
    DISTINCT-POWER FORMS (all l):
    1. 5-term direct sum
    2. 6+ term direct sum
    3. l + (3-term)
    4. l + (4-term)
    5. l + (special gap forms)
    8. 4-term direct sum
    
    REPEATED-POWER FORMS (l >= 3):
    R1. 4-term with repetition
    R2. 5-term with repetition
    R3. 6+ term with repetition
    R4. l + (3-term with repetition)
    R5. l + (4-term with repetition)
    """
    num_terms = len(powers)
    has_l = (1 in powers)
    has_1 = (0 in powers)
    has_repeat = (len(powers) != len(set(powers)))
    unique_count = len(set(powers))
    
    # ── DISTINCT-POWER FORMS ──
    if not has_repeat:
        # Direct sums (no l^1, no l^0)
        if not has_l and not has_1:
            if num_terms == 4:
                return "8", "4-term direct (distinct)"
            elif num_terms == 5:
                return "1", "5-term direct (distinct)"
            elif num_terms >= 6:
                return "2", f"{num_terms}-term direct (distinct)"
        
        # Adding l (has l^1, no l^0)
        if has_l and not has_1:
            remaining = [p for p in powers if p != 1]
            if len(remaining) == 3:
                return "3", "l + 3-term (distinct)"
            elif len(remaining) == 4:
                return "4", "l + 4-term (distinct)"
            elif len(remaining) == 5:
                return "5", "l + 5-term (distinct)"
    
    # ── REPEATED-POWER FORMS (l >= 3 only) ──
    if l >= 3 and has_repeat:
        # Direct sums with repetition
        if not has_l and not has_1:
            if num_terms == 4:
                return "R1", f"4-term direct ({unique_count}-distinct, repeated)"
            elif num_terms == 5:
                return "R2", f"5-term direct ({unique_count}-distinct, repeated)"
            elif num_terms >= 6:
                return "R3", f"{num_terms}-term direct ({unique_count}-distinct, repeated)"
        
        # Adding l with repetition (including multiple l's)
        if has_l and not has_1:
            # Count how many l^1's there are
            l_count = powers.count(1)
            remaining = [p for p in powers if p != 1]
            remaining_unique = len(set(remaining))
            
            # Special case: multiple l^1's (e.g., l^m + l^1 + l^1 + l^1)
            if l_count >= 2:
                if len(remaining) == 0:
                    # Only l^1's (e.g., 4*l)
                    return "R7", f"{l_count}*l (only l^1)"
                elif len(remaining) == 1:
                    # One other power + multiple l's
                    return "R8", f"l^m + {l_count}*l"
                elif len(remaining) == 2:
                    return "R9", f"2-term + {l_count}*l"
                elif len(remaining) >= 3:
                    return "R10", f"{len(remaining)}-term + {l_count}*l"
            
            # Single l^1 with repeated other powers
            if len(remaining) == 3:
                return "R4", f"l + 3-term ({remaining_unique}-distinct, repeated)"
            elif len(remaining) == 4:
                return "R5", f"l + 4-term ({remaining_unique}-distinct, repeated)"
            elif len(remaining) >= 5:
                return "R6", f"l + {len(remaining)}-term ({remaining_unique}-distinct, repeated)"
    
    return None, None


def verify_m3_for_l(l, N):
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
        return True
    
    # Classify all values
    form_counts = Counter()
    classified = 0
    unclassified_examples = []
    
    for n, m, powers in m3_values:
        form, desc = classify_m3(l, n, powers, m)
        if form:
            form_counts[form] += 1
            classified += 1
        else:
            if len(unclassified_examples) < 5:
                unclassified_examples.append((n, m, powers))
    
    # Report results
    print(f"\n  Classification Results:")
    print(f"    Classified:   {classified:4d} ({100*classified/len(m3_values):.1f}%)")
    print(f"    Unclassified: {len(m3_values)-classified:4d} ({100*(len(m3_values)-classified)/len(m3_values):.1f}%)")
    
    if form_counts:
        print(f"\n  Form Distribution:")
        for form in sorted(form_counts.keys()):
            count = form_counts[form]
            pct = 100 * count / len(m3_values)
            print(f"    Form {form:3s}: {count:4d} ({pct:5.1f}%)")
    
    if unclassified_examples:
        print(f"\n  Unclassified Examples:")
        for n, m, powers in unclassified_examples:
            unique = len(set(powers))
            power_str = '+'.join([f'l^{p}' for p in powers])
            print(f"    n={n:5d}, m={m}, {len(powers)}-term ({unique}-distinct): {power_str}")
    
    passed = (classified == len(m3_values))
    print(f"\n  RESULT: {'PASS - 100% classified' if passed else f'FAIL - {len(m3_values)-classified} unclassified'}")
    
    return passed


# ═══════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════

print("="*70)
print("COMPLETE m+3 VERIFICATION FOR l=2,3,4,5")
print("="*70)

results = {}

# l=2: Use larger N since we have more data
print("\n" + "="*70)
print("VERIFYING l=2 (using corrected forms)")
print("="*70)
results[2] = verify_m3_for_l(2, N=10000)

# l=3,4,5: Smaller N is fine
for l in [3, 4, 5]:
    results[l] = verify_m3_for_l(l, N=3000)

# Final summary
print(f"\n{'='*70}")
print("FINAL SUMMARY")
print(f"{'='*70}")
for l in [2, 3, 4, 5]:
    status = "PASS ✓" if results[l] else "FAIL ✗"
    print(f"  l={l}: {status}")
print(f"{'='*70}")

all_pass = all(results.values())
if all_pass:
    print("ALL TESTS PASSED - m+3 classification complete for l=2,3,4,5 ✓")
else:
    print("SOME TESTS FAILED - need to refine classification")
