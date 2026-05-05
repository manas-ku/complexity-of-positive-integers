import math
from collections import Counter


def load_dump(path, max_n=None):
    comp = {}
    with open(path) as f:
        for line in f:
            parts = line.split()
            if len(parts) != 2:
                continue
            n, c = int(parts[0]), int(parts[1])
            if max_n is None or n <= max_n:
                comp[n] = c
    return comp


def m_of(l, n):
    m = 0
    while l ** (m + 1) < n:
        m += 1
    return m


def digits(l, n):
    d = {}
    p = 0
    while n:
        r = n % l
        if r:
            d[p] = r
        n //= l
        p += 1
    return d


def classify(l, n, m):
    d = digits(l, n)
    if not d:
        return None
    if max(d) != m:
        return None
    ds = sum(d.values())
    exps = sorted(d.keys(), reverse=True)

    # A: digit-sum 3, leading exponent m
    if ds == 3:
        return "A_digit_sum_3"

    # B: four distinct powers balanced: l^m+l^u+l^v+l^r, m+r=u+v
    if ds == 4 and len(exps) == 4 and all(d[e] == 1 for e in exps):
        if exps[0] + exps[3] == exps[1] + exps[2]:
            return "B_balanced_4_distinct"

    # C: repeated-middle balanced: l^m + 2 l^s + l^r, m+r=2s
    if ds == 4 and len(exps) == 3:
        twos = [e for e in exps if d[e] == 2]
        ones = [e for e in exps if d[e] == 1]
        if len(twos) == 1 and len(ones) == 2:
            s = twos[0]
            other = sorted(ones, reverse=True)
            if other[0] == m:
                r = other[1]
                if m > s > r >= 1 and m + r == 2 * s:
                    return "C_repeated_middle_balanced"

    # D3: l=3 extra hard-case family: 3^m + 3^(m-2) + 2*3^(m-3)
    if l == 3 and ds == 4 and len(exps) == 3:
        if d.get(m) == 1 and d.get(m - 2) == 1 and d.get(m - 3) == 2:
            return "D_l3_extra_hard_case"

    return None


def verify(l, path, max_n=None):
    comp = load_dump(path, max_n=max_n)
    counts = Counter()
    misses = []
    total = 0
    for n, c in sorted(comp.items()):
        m = m_of(l, n)
        if c == m + 2:
            total += 1
            form = classify(l, n, m)
            if form:
                counts[form] += 1
            else:
                counts["UNCLASSIFIED"] += 1
                if len(misses) < 20:
                    misses.append((n, m, c, digits(l, n)))
    print(f"\n===== l={l}, N={max(comp) if comp else 0} =====")
    print(f"total m+2: {total}")
    for k, v in counts.most_common():
        print(f"  {k}: {v}")
    if misses:
        print("first misses:")
        for x in misses:
            print(f"  n={x[0]}, m={x[1]}, comp={x[2]}, digits={x[3]}")
    else:
        print("  ALL CLASSIFIED")


if __name__ == "__main__":
    verify(3, "data/dumps/fast_l3.txt")
    verify(4, "data/dumps/fast_l4.txt")
    verify(5, "data/dumps/fast_l5.txt")
