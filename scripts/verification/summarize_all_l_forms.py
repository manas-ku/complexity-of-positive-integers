import glob
import os
import re
from collections import Counter, defaultdict


def load_dump(path):
    comp = {}
    with open(path) as f:
        for line in f:
            p = line.split()
            if len(p) == 2:
                comp[int(p[0])] = int(p[1])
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


def dd_from_terms(terms):
    d = defaultdict(int)
    for e in terms:
        if e < 1:
            return None
        d[e] += 1
    return dict(d)


def is_product_two_m1(l, d, m):
    for p in range(1, m + 1):
        r = m - p
        if r < 1:
            continue
        for q in range(1, p + 1):
            for s in range(1, r + 1):
                if dd_from_terms([p + r, p + s, q + r, q + s]) == d:
                    return True
    return False


def classify(l, n, m):
    d = digits(l, n)
    if not d or max(d) != m:
        return "BAD_LEADING"
    ds = sum(d.values())
    exps = sorted(d, reverse=True)

    if ds == 3:
        return "A_digit_sum_3"

    if is_product_two_m1(l, d, m):
        return "B_product_two_m1"

    if ds == 4 and len(exps) <= 2 and all(1 <= d[e] <= l - 1 for e in exps):
        return "C_coeff_sum_4_len_le_2"

    if ds == 4 and len(exps) == 3 and d.get(m, 0) == 1 and d.get(m - 1, 0) >= 1:
        return "D_top_adjacent_ds4"

    if ds == 4 and len(exps) == 3 and d.get(m, 0) == 1 and d.get(m - 2, 0) == 1 and d.get(m - 3, 0) == 2:
        return "E_hard_gap_m_m2_2m3"

    return "UNCLASSIFIED"


def signature(l, n):
    d = digits(l, n)
    m = max(d)
    return tuple((m-e, d[e]) for e in sorted(d, reverse=True))


def verify_file(path):
    l = int(re.search(r"fast_l(\d+)\.txt$", path).group(1))
    comp = load_dump(path)
    counts = Counter()
    sigs = Counter()
    ex = {}
    total = 0
    for n, c in sorted(comp.items()):
        m = m_of(l, n)
        if c != m + 2:
            continue
        total += 1
        form = classify(l, n, m)
        counts[form] += 1
        if form == "UNCLASSIFIED":
            sig = signature(l, n)
            sigs[sig] += 1
            ex.setdefault(sig, (n, m, digits(l, n)))
    return l, max(comp), total, counts, sigs, ex


if __name__ == "__main__":
    paths = sorted(glob.glob("data/dumps/fast_l*.txt"), key=lambda p: int(re.search(r"fast_l(\d+)\.txt$", p).group(1)))
    for path in paths:
        l, N, total, counts, sigs, ex = verify_file(path)
        print(f"\n===== l={l}, N={N}, total_m+2={total} =====")
        for k, v in counts.most_common():
            print(f"  {k}: {v}")
        if counts["UNCLASSIFIED"]:
            print("  misses:")
            for sig, cnt in sigs.most_common(10):
                n, m, d = ex[sig]
                print(f"    {sig}: {cnt}; example n={n}, m={m}, digits={d}")
