"""
Verify generalized m+1 and m+2 classification for l-complexity (l=3,4,5)

m+1 theorem: ||n||_l = m+1 iff n = l^(m+1) or n = l^m + l^t for 1 <= t <= m
m+2 theorem: ||n||_l = m+2 iff n is one of 4 distinct-power forms (a)-(d)
             PLUS additional repeated-power forms (a'),(b'),(c') for l>=3
"""

import math
from collections import Counter


def compute_l_complexity(l, N):
    """Compute l-complexity for all multiples of l up to N using DP."""
    comp = {}
    comp[l] = 1
    for n in range(l, N + 1, l):
        if n == l:
            continue
        best = float('inf')
        # Addition: n = a + b
        for a in range(l, n, l):
            b = n - a
            if b >= l and a in comp and b in comp:
                best = min(best, comp[a] + comp[b])
        # Multiplication: n = a * b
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
    """
    Get powers list in base-l representation (with repetition for coefficients).
    e.g. for l=3, n=15=1*3^2 + 2*3^1 => [2, 1, 1]
    """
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


def check_m1_form(l, n, m):
    """Check if n matches m+1 form: l^(m+1) or l^m + l^t for 1 <= t <= m"""
    if n == l**(m + 1):
        return True, f"l^{m+1}"
    for t in range(1, m + 1):
        if n == l**m + l**t:
            return True, f"l^{m}+l^{t}"
    return False, None


def check_m2_form(l, n, m, powers):
    """
    Check if n matches one of the m+2 forms.
    Returns (form_label, description) or (None, None).
    """
    has_repeat = (len(powers) != len(set(powers)))
    unique = sorted(set(powers), reverse=True)

    # ── DISTINCT-POWER FORMS (all l >= 2) ──

    # Form (a): l^m + l^s1 + l^s2, m > s1 > s2 >= 1
    if not has_repeat and len(powers) == 3:
        p0, p1, p2 = powers
        if p0 == m and p0 > p1 > p2 >= 1:
            return "(a)", f"l^{m}+l^{p1}+l^{p2}"

    # Form (b): l^m + l^s1 + l^s2 + l^s3, m > s1 > s2 > s3 >= 2, m+s3 = s1+s2
    if not has_repeat and len(powers) == 4:
        p0, p1, p2, p3 = powers
        if p0 == m and p0 > p1 > p2 > p3 >= 2 and p0 + p3 == p1 + p2:
            return "(b)", f"l^{m}+l^{p1}+l^{p2}+l^{p3} balanced"

    # Form (c): l^m + l^(m-(l+1)) + l^s + l^(s-1), m >= s+l+1 >= 2l+2
    if not has_repeat and len(powers) == 4:
        p0, p1, p2, p3 = powers
        if (p0 == m and
                p1 == m - (l + 1) and
                p3 == p2 - 1 and
                p0 >= p2 + l + 1 and
                p2 + l + 1 >= 2 * l + 2):
            return "(c)", f"l^{m}+l^{p1}+l^{p2}+l^{p3} gap(l+1)"

    # Form (d): l^m + l^(m-(l^2-1)) + l^(m-l^2) + l^(m-(l^2+1)), m >= l^2+3
    if not has_repeat and len(powers) == 4:
        p0, p1, p2, p3 = powers
        l2 = l * l
        if (p0 == m and
                p1 == m - (l2 - 1) and
                p2 == m - l2 and
                p3 == m - (l2 + 1) and
                m >= l2 + 3):
            return "(d)", f"l^{m}+l^{p1}+l^{p2}+l^{p3} gap(l^2)"

    # ── REPEATED-POWER FORMS (l >= 3 only) ──
    if l >= 3 and has_repeat:
        if len(unique) == 1:
            # e.g. 3*l^m or 4*l^m — single power with coefficient 2..l-1
            return "(e')", f"{len(powers)}*l^{unique[0]} (single power, coeff>1)"
        if len(unique) == 2:
            return "(a')", "2-distinct-powers with repetition"
        if len(unique) == 3:
            return "(b')", "3-distinct-powers with repetition"
        if len(unique) == 4:
            return "(c')", "4-distinct-powers with repetition"
        if len(unique) >= 5:
            return "(d')", f"{len(unique)}-distinct-powers with repetition"

    return None, None


def verify_for_l(l, N):
    print(f"\n{'='*65}")
    print(f"  l = {l},  N = {N}")
    print(f"{'='*65}")

    comp = compute_l_complexity(l, N)
    multiples = list(range(l, N + 1, l))

    # ── m+1 verification ──
    m1_total = m1_correct = m1_wrong = 0
    m1_wrong_examples = []

    for n in multiples:
        m = get_m(l, n)
        if comp.get(n, float('inf')) == m + 1:
            m1_total += 1
            ok, label = check_m1_form(l, n, m)
            if ok:
                m1_correct += 1
            else:
                m1_wrong += 1
                if len(m1_wrong_examples) < 5:
                    m1_wrong_examples.append((n, m, comp[n], get_base_l_powers(l, n)))

    print(f"\n  m+1 Classification:")
    print(f"    Total with ||n||_l = m+1 : {m1_total}")
    if m1_total:
        print(f"    Correctly classified      : {m1_correct}  ({100*m1_correct/m1_total:.1f}%)")
    if m1_wrong:
        print(f"    UNCLASSIFIED              : {m1_wrong}  *** PROBLEM ***")
        for ex in m1_wrong_examples:
            print(f"      n={ex[0]}, m={ex[1]}, ||n||={ex[2]}, powers={ex[3]}")

    # ── m+2 verification ──
    m2_total = m2_correct = m2_wrong = 0
    form_counts = Counter()
    m2_wrong_examples = []

    for n in multiples:
        m = get_m(l, n)
        if comp.get(n, float('inf')) == m + 2:
            m2_total += 1
            powers = get_base_l_powers(l, n)
            form, desc = check_m2_form(l, n, m, powers)
            if form:
                m2_correct += 1
                form_counts[form] += 1
            else:
                m2_wrong += 1
                if len(m2_wrong_examples) < 5:
                    m2_wrong_examples.append((n, m, comp[n], powers))

    print(f"\n  m+2 Classification:")
    print(f"    Total with ||n||_l = m+2 : {m2_total}")
    if m2_total:
        print(f"    Correctly classified      : {m2_correct}  ({100*m2_correct/m2_total:.1f}%)")
        print(f"    Form counts:")
        for form in sorted(form_counts):
            pct = 100 * form_counts[form] / m2_total
            print(f"      Form {form:5s}: {form_counts[form]:4d}  ({pct:.1f}%)")
    if m2_wrong:
        print(f"    UNCLASSIFIED              : {m2_wrong}  *** PROBLEM ***")
        for ex in m2_wrong_examples:
            print(f"      n={ex[0]}, m={ex[1]}, ||n||={ex[2]}, powers={ex[3]}")

    passed = (m1_wrong == 0 and m2_wrong == 0)
    print(f"\n  RESULT: {'ALL GOOD - 100% classified' if passed else 'ISSUES FOUND'}")
    return passed


if __name__ == "__main__":
    print("Verifying generalized m+1 and m+2 for l-complexity")
    print("l = 3, 4, 5   |   N = 2000 for each\n")

    results = {}
    for l in [3, 4, 5]:
        results[l] = verify_for_l(l, N=2000)

    print(f"\n{'='*65}")
    print("FINAL SUMMARY")
    print(f"{'='*65}")
    for l, ok in results.items():
        print(f"  l={l}: {'PASS' if ok else 'FAIL'}")
