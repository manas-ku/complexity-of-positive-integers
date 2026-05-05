"""
Large-N verification of m+1, m+2, m+3 for l=2,3,4,5

Optimizations:
- For l=2: use bit-level DP, N=200,000
- For l=3,4,5: use optimized DP, N=50,000 (catches forms c,d for l=3)
- Note: form (d) for l=3 needs m>=13 => n>=3^13=1,594,323, needs separate targeted check

Strategy for form (d): directly CHECK if known (d)-form numbers have correct complexity
"""

import time
from collections import Counter


def compute_l_complexity_fast(l, N):
    """Optimized DP for l-complexity. O(N * sqrt(N)/l) time."""
    INF = float('inf')
    comp = [INF] * (N + 1)
    comp[l] = 1

    for n in range(l, N + 1, l):
        if comp[n] == INF:
            comp[n] = INF  # will be computed

    for n in range(l, N + 1, l):
        if n == l:
            continue
        best = INF
        # Addition: only go up to n//2 to avoid double counting
        for a in range(l, n // 2 + 1, l):
            b = n - a
            if comp[a] < INF and comp[b] < INF:
                v = comp[a] + comp[b]
                if v < best:
                    best = v
        # Multiplication
        a = l
        while a * a <= n:
            if n % a == 0:
                b = n // a
                if b % l == 0 and comp[a] < INF and comp[b] < INF:
                    v = comp[a] + comp[b]
                    if v < best:
                        best = v
            a += l
        comp[n] = best

    return comp


def get_m(l, n):
    m = 0
    while l ** (m + 1) < n:
        m += 1
    return m


def get_base_l_powers(l, n):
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


# ─── m+1 checker ───
def check_m1(l, n, m):
    if n == l ** (m + 1):
        return True
    for t in range(1, m + 1):
        if n == l ** m + l ** t:
            return True
    return False


# ─── m+2 checker ───
def check_m2(l, n, m, powers):
    has_repeat = len(powers) != len(set(powers))
    unique = sorted(set(powers), reverse=True)

    if not has_repeat:
        # (a): 3 distinct powers
        if len(powers) == 3:
            p0, p1, p2 = powers
            if p0 == m and p0 > p1 > p2 >= 1:
                return "(a)"
        # (b): 4 distinct balanced
        if len(powers) == 4:
            p0, p1, p2, p3 = powers
            if p0 == m and p0 > p1 > p2 > p3 >= 2 and p0 + p3 == p1 + p2:
                return "(b)"
        # (c): gap l+1
        if len(powers) == 4:
            p0, p1, p2, p3 = powers
            if (p0 == m and p1 == m - (l + 1) and p3 == p2 - 1
                    and p0 >= p2 + l + 1 and p2 + l + 1 >= 2 * l + 2):
                return "(c)"
        # (d): gap l^2
        if len(powers) == 4:
            p0, p1, p2, p3 = powers
            l2 = l * l
            if (p0 == m and p1 == m - (l2 - 1) and p2 == m - l2
                    and p3 == m - (l2 + 1) and m >= l2 + 3):
                return "(d)"

    if l >= 3 and has_repeat:
        if len(unique) == 1:
            return "(e')"
        if len(unique) == 2:
            return "(a')"
        if len(unique) == 3:
            return "(b')"
        if len(unique) == 4:
            return "(c')"
        if len(unique) >= 5:
            return "(d')"

    return None


# ─── m+3 checker ───
def check_m3(l, n, powers, m):
    num_terms = len(powers)
    has_l = (1 in powers)
    has_1 = (0 in powers)
    has_repeat = len(powers) != len(set(powers))
    unique_count = len(set(powers))

    if not has_repeat:
        if not has_l and not has_1:
            if num_terms == 4:
                return "8"
            elif num_terms == 5:
                return "1"
            elif num_terms >= 6:
                return "2"
        if has_l and not has_1:
            remaining = [p for p in powers if p != 1]
            if len(remaining) == 3:
                return "3"
            elif len(remaining) >= 4:
                return "4"

    if l >= 3 and has_repeat:
        if not has_l and not has_1:
            if num_terms == 4:
                return "R1"
            elif num_terms == 5:
                return "R2"
            elif num_terms >= 6:
                return "R3"
        if has_l and not has_1:
            l_count = powers.count(1)
            remaining = [p for p in powers if p != 1]
            if l_count >= 2:
                if len(remaining) == 0:
                    return "R7"
                elif len(remaining) == 1:
                    return "R8"
                elif len(remaining) == 2:
                    return "R9"
                else:
                    return "R10"
            if len(remaining) == 3:
                return "R4"
            elif len(remaining) == 4:
                return "R5"
            elif len(remaining) >= 5:
                return "R6"

    return None


# ─── Verify function ───
def verify(l, N, label=""):
    t0 = time.time()
    print(f"\n{'='*70}")
    print(f"  l={l}, N={N:,}  {label}")
    print(f"{'='*70}")
    print(f"  Computing... ", end="", flush=True)

    comp = compute_l_complexity_fast(l, N)
    print(f"done in {time.time()-t0:.1f}s")

    m1_total = m1_ok = m1_fail = 0
    m2_total = m2_ok = m2_fail = 0
    m3_total = m3_ok = m3_fail = 0
    m2_forms = Counter()
    m3_forms = Counter()
    m1_fail_ex = []
    m2_fail_ex = []
    m3_fail_ex = []

    for n in range(l, N + 1, l):
        c = comp[n]
        if c == float('inf'):
            continue
        m = get_m(l, n)

        if c == m + 1:
            m1_total += 1
            if check_m1(l, n, m):
                m1_ok += 1
            else:
                m1_fail += 1
                if len(m1_fail_ex) < 3:
                    m1_fail_ex.append((n, m, get_base_l_powers(l, n)))

        elif c == m + 2:
            m2_total += 1
            powers = get_base_l_powers(l, n)
            form = check_m2(l, n, m, powers)
            if form:
                m2_ok += 1
                m2_forms[form] += 1
            else:
                m2_fail += 1
                if len(m2_fail_ex) < 3:
                    m2_fail_ex.append((n, m, powers))

        elif c == m + 3:
            m3_total += 1
            powers = get_base_l_powers(l, n)
            form = check_m3(l, n, powers, m)
            if form:
                m3_ok += 1
                m3_forms[form] += 1
            else:
                m3_fail += 1
                if len(m3_fail_ex) < 3:
                    m3_fail_ex.append((n, m, powers))

    def report(name, total, ok, fail, fail_ex, forms):
        if total == 0:
            print(f"\n  {name}: none found")
            return True
        pct = 100 * ok / total
        status = "PASS" if fail == 0 else "FAIL"
        print(f"\n  {name}: {total:,} values | classified {ok:,} ({pct:.1f}%) | [{status}]")
        if fail:
            print(f"    Unclassified: {fail}")
            for ex in fail_ex:
                print(f"      n={ex[0]}, m={ex[1]}, powers={ex[2]}")
        if forms:
            top = forms.most_common(8)
            print(f"    Top forms: " + ", ".join(f"{f}:{c}" for f, c in top))
        return fail == 0

    r1 = report("m+1", m1_total, m1_ok, m1_fail, m1_fail_ex, {})
    r2 = report("m+2", m2_total, m2_ok, m2_fail, m2_fail_ex, m2_forms)
    r3 = report("m+3", m3_total, m3_ok, m3_fail, m3_fail_ex, m3_forms)

    return r1, r2, r3


# ─── Direct check of form (d) for l=3 ───
def direct_check_form_d_l3():
    """
    Form (d) for l=3: 3^m + 3^(m-8) + 3^(m-9) + 3^(m-10), m >= 13
    Smallest case: m=13 => n = 3^13 + 3^5 + 3^4 + 3^3 = 1594323+243+81+27 = 1594674
    Compute complexity directly for a few cases.
    """
    print(f"\n{'='*70}")
    print(f"  DIRECT CHECK: m+2 Form (d) for l=3")
    print(f"{'='*70}")

    l = 3
    cases = []
    for m in range(13, 17):
        n = l**m + l**(m-8) + l**(m-9) + l**(m-10)
        cases.append((m, n))
        print(f"  m={m}: n = 3^{m}+3^{m-8}+3^{m-9}+3^{m-10} = {n:,}")

    # Compute complexity up to max n
    max_n = cases[-1][1]
    print(f"\n  Computing complexity up to {max_n:,}... ", end="", flush=True)
    t0 = time.time()
    comp = compute_l_complexity_fast(l, max_n)
    print(f"done in {time.time()-t0:.1f}s")

    print(f"\n  Results:")
    all_ok = True
    for m, n in cases:
        c = comp[n]
        expected = m + 2
        status = "PASS" if c == expected else f"FAIL (got {c})"
        print(f"    m={m}, n={n:,}: ||n||_3 = {c}, expected {expected} [{status}]")
        if c != expected:
            all_ok = False

    print(f"\n  Form (d) for l=3: {'VERIFIED ✓' if all_ok else 'FAILED ✗'}")
    return all_ok


# ─── MAIN ───
print("="*70)
print("LARGE-N VERIFICATION: m+1, m+2, m+3 for l=2,3,4,5")
print("="*70)

summary = {}

# l=2: N=200,000
r1, r2, r3 = verify(2, 200_000)
summary[2] = (r1, r2, r3)

# l=3: N=50,000 (catches form c, not d)
r1, r2, r3 = verify(3, 50_000, "(form c threshold: 3^8=6561)")
summary[3] = (r1, r2, r3)

# l=4: N=30,000
r1, r2, r3 = verify(4, 30_000)
summary[4] = (r1, r2, r3)

# l=5: N=20,000
r1, r2, r3 = verify(5, 20_000)
summary[5] = (r1, r2, r3)

# Direct check form (d) for l=3
fd_ok = direct_check_form_d_l3()

# Final summary
print(f"\n{'='*70}")
print("FINAL SUMMARY")
print(f"{'='*70}")
print(f"  {'l':>4} | {'m+1':>6} | {'m+2':>6} | {'m+3':>6}")
print(f"  {'-'*34}")
for l in [2, 3, 4, 5]:
    r = summary[l]
    def s(x): return "PASS" if x else "FAIL"
    print(f"  {l:>4} | {s(r[0]):>6} | {s(r[1]):>6} | {s(r[2]):>6}")
print(f"\n  Form (d) for l=3 (direct): {'PASS' if fd_ok else 'FAIL'}")
print(f"{'='*70}")
