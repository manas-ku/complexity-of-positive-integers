"""
Read complexity dump files and classify m+1, m+2, m+3 values.
"""

from collections import Counter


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


def check_m1(l, n, m):
    if n == l ** (m + 1):
        return True
    for t in range(1, m + 1):
        if n == l ** m + l ** t:
            return True
    return False


def check_m2(l, n, m, powers):
    has_repeat = len(powers) != len(set(powers))
    unique = sorted(set(powers), reverse=True)

    if not has_repeat:
        if len(powers) == 3:
            p0, p1, p2 = powers
            if p0 == m and p0 > p1 > p2 >= 1:
                return "(a)"
        if len(powers) == 4:
            p0, p1, p2, p3 = powers
            if p0 == m and p0 > p1 > p2 > p3 >= 2 and p0 + p3 == p1 + p2:
                return "(b)"
        if len(powers) == 4:
            p0, p1, p2, p3 = powers
            if (p0 == m and p1 == m - (l + 1) and p3 == p2 - 1
                    and p0 >= p2 + l + 1 and p2 + l + 1 >= 2 * l + 2):
                return "(c)"
        if len(powers) == 4:
            p0, p1, p2, p3 = powers
            l2 = l * l
            if (p0 == m and p1 == m - (l2 - 1) and p2 == m - l2
                    and p3 == m - (l2 + 1) and m >= l2 + 3):
                return "(d)"
        # Form (e): l^m + l^(m-(l^2+1)) + l^(m-(l^2+2)) + l^(m-(l^2+3))
        # gaps: [l^2+1, 1, 1]  -- distinct from form (d) which has [l^2-1, 1, 1]
        if len(powers) == 4:
            p0, p1, p2, p3 = powers
            l2 = l * l
            if (p0 == m and p1 == m - (l2 + 1) and p2 == m - (l2 + 2)
                    and p3 == m - (l2 + 3) and m >= l2 + 3):
                return "(e)"

    if l >= 3 and has_repeat:
        if len(unique) == 1:
            return "(e')"
        if len(unique) == 2:
            return "(a')"
        if len(unique) == 3:
            return "(b')"
        if len(unique) >= 4:
            return "(c')"

    return None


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


def process_file(l, filename):
    print(f"\n{'='*70}")
    print(f"  l={l}  file={filename}")
    print(f"{'='*70}")

    try:
        with open(filename) as f:
            lines = f.readlines()
    except FileNotFoundError:
        print(f"  File not found: {filename}")
        return

    data = {}
    for line in lines:
        parts = line.strip().split()
        if len(parts) == 2:
            n, c = int(parts[0]), int(parts[1])
            data[n] = c

    N = max(data.keys())
    print(f"  Loaded {len(data):,} values, max n={N:,}")

    m1_total = m1_ok = m1_fail = 0
    m2_total = m2_ok = m2_fail = 0
    m3_total = m3_ok = m3_fail = 0
    m2_forms = Counter()
    m3_forms = Counter()
    m1_fail_ex = []
    m2_fail_ex = []
    m3_fail_ex = []

    for n, c in data.items():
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
        print(f"\n  {name}: {total:,} values | {ok:,} classified ({pct:.1f}%) | [{status}]")
        if fail:
            print(f"    UNCLASSIFIED: {fail}")
            for ex in fail_ex:
                print(f"      n={ex[0]}, m={ex[1]}, powers={ex[2]}")
        if forms:
            top = sorted(forms.items(), key=lambda x: -x[1])
            print(f"    Forms: " + "  ".join(f"{f}:{c}({100*c/total:.0f}%)" for f, c in top))
        return fail == 0

    r1 = report("m+1", m1_total, m1_ok, m1_fail, m1_fail_ex, {})
    r2 = report("m+2", m2_total, m2_ok, m2_fail, m2_fail_ex, m2_forms)
    r3 = report("m+3", m3_total, m3_ok, m3_fail, m3_fail_ex, m3_forms)

    return r1, r2, r3


print("="*70)
print("LARGE-N VERIFICATION FROM C++ DUMP FILES")
print("="*70)

results = {}
configs = [
    (2, "fast_l2.txt"),
    (3, "fast_l3.txt"),
    (4, "fast_l4.txt"),
    (5, "fast_l5.txt"),
]

for l, fname in configs:
    r = process_file(l, fname)
    if r:
        results[l] = r

print(f"\n{'='*70}")
print("FINAL SUMMARY")
print(f"{'='*70}")
print(f"  {'l':>3} | {'m+1':>6} | {'m+2':>6} | {'m+3':>6}")
print(f"  {'-'*32}")
for l in [2, 3, 4, 5]:
    if l in results:
        r = results[l]
        def s(x): return "PASS" if x else "FAIL"
        print(f"  {l:>3} | {s(r[0]):>6} | {s(r[1]):>6} | {s(r[2]):>6}")
print(f"{'='*70}")
