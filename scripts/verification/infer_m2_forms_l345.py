import math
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


def poster_classify(l, n, m):
    d = digits(l, n)
    if not d or max(d) != m:
        return None
    exps = sorted(d, reverse=True)
    ds = sum(d.values())

    # (a) three powers. Allow coefficients via repeated exponents? here strict ds=3.
    if ds == 3:
        return "a_digit_sum_3"

    # (b) four distinct balanced
    if ds == 4 and len(exps) == 4 and all(d[e] == 1 for e in exps):
        if exps[0] + exps[3] == exps[1] + exps[2]:
            return "b_balanced_4"

    # equal-middle balanced from general product: l^m + 2l^s + l^r, m+r=2s
    if ds == 4 and len(exps) == 3:
        twos = [e for e in exps if d[e] == 2]
        ones = [e for e in exps if d[e] == 1]
        if len(twos) == 1 and len(ones) == 2 and m in ones:
            s = twos[0]
            r = min(ones)
            if m > s > r >= 1 and m + r == 2*s:
                return "b_equal_middle_coeff"

    # (c) poster: l^m1 + l^(m1-(l+1)) + l^m2 + l^(m2-1)
    # strict distinct powers only; if collisions, coefficient handled by digits.
    gap = l + 1
    for m2 in range(1, m - gap + 1):
        terms = [m, m-gap, m2, m2-1]
        if min(terms) >= 1 and m >= m2 + gap:
            dd = defaultdict(int)
            for e in terms:
                dd[e] += 1
            if dict(dd) == d:
                return "c_poster_gap_lplus1"

    # (d) poster: l^m + l^(m-(l^2-1)) + l^(m-l^2) + l^(m-(l^2+1))
    terms = [m, m-(l*l-1), m-l*l, m-(l*l+1)]
    if min(terms) >= 1:
        dd = defaultdict(int)
        for e in terms:
            dd[e] += 1
        if dict(dd) == d:
            return "d_poster_l2_gap"

    # (e) c*l^m + d*l^s, 2<=c,d<=l-1
    if len(exps) == 2 and m in exps:
        s = min(exps)
        if 2 <= d[m] <= l-1 and 2 <= d[s] <= l-1:
            return "e_two_coeff"

    # (f) c*l^m, 2<=c<=l-1
    if len(exps) == 1 and exps[0] == m and 2 <= d[m] <= l-1:
        return "f_one_coeff"

    return None


def signature(l, n):
    d = digits(l, n)
    m = max(d)
    rel = []
    for e in sorted(d, reverse=True):
        rel.append((m-e, d[e]))
    return tuple(rel)


def verify(l, path):
    comp = load_dump(path)
    total = 0
    counts = Counter()
    misses = []
    sigs = Counter()
    examples = {}
    for n, c in sorted(comp.items()):
        m = m_of(l, n)
        if c != m + 2:
            continue
        total += 1
        form = poster_classify(l, n, m)
        if form:
            counts[form] += 1
        else:
            counts["UNCLASSIFIED"] += 1
            sig = signature(l, n)
            sigs[sig] += 1
            examples.setdefault(sig, (n, m, digits(l, n)))
            if len(misses) < 25:
                misses.append((n, m, digits(l, n), sig))
    print(f"\n===== l={l}, N={max(comp)} =====")
    print(f"total m+2 = {total}")
    for k, v in counts.most_common():
        print(f"  {k}: {v}")
    if counts["UNCLASSIFIED"]:
        print("top unclassified relative signatures (offset from leading exponent, coeff):")
        for sig, cnt in sigs.most_common(20):
            n, m, d = examples[sig]
            print(f"  {sig}: {cnt}; example n={n}, m={m}, digits={d}")
    else:
        print("ALL CLASSIFIED")


if __name__ == "__main__":
    verify(3, "data/dumps/fast_l3.txt")
    verify(4, "data/dumps/fast_l4.txt")
    verify(5, "data/dumps/fast_l5.txt")
