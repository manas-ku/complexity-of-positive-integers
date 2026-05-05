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


def classify(l, n, m):
    d = digits(l, n)
    if not d or max(d) != m:
        return None
    ds = sum(d.values())
    exps = sorted(d, reverse=True)

    # A: any base-l digit pattern with total digit sum 3 and leading exponent m.
    if ds == 3:
        return "A_digit_sum_3"

    # B/C unified: product of two m+1 two-term forms:
    # (l^p+l^q)(l^r+l^s), with p+r=m. This includes:
    # - four distinct balanced powers
    # - repeated middle l^m+2l^x+l^y
    # - coefficient collisions such as 2l^u+2l^v when both pairs collide.
    max_e = m
    for p in range(1, max_e + 1):
        r = m - p
        if r < 1:
            continue
        for q in range(1, p + 1):
            for s in range(1, r + 1):
                cand = dd_from_terms([p + r, p + s, q + r, q + s])
                if cand == d:
                    return "B_product_two_m1_forms"

    # D: pure coefficient partition of 4 over one or two powers:
    # c*l^u + d*l^v, c+d=4, including one-power 4*l^u when legal.
    # This is coefficient version of four powers after collisions not necessarily from balanced product.
    if ds == 4 and len(exps) <= 2 and all(1 <= d[e] <= l - 1 for e in exps):
        return "D_coeff_sum_4_len_le_2"

    # E: high-pair plus low coefficient 2 family seen in l=3 and l>=5:
    # l^m + c*l^(m-1) + d*l^r with c+d=4? General observed: coeffs sum 4 over 2 or 3 positions.
    # Let this be general digit-sum 4 with leading coeff 1 and next-to-leading coeff >=1.
    if ds == 4 and len(exps) == 3 and d.get(m, 0) == 1 and d.get(m - 1, 0) >= 1:
        return "E_adjacent_top_digit_sum_4"

    return None


def signature(l, n):
    d = digits(l, n)
    m = max(d)
    return tuple((m - e, d[e]) for e in sorted(d, reverse=True))


def verify(l, path):
    comp = load_dump(path)
    counts = Counter()
    sigs = Counter()
    examples = {}
    total = 0
    for n, c in sorted(comp.items()):
        m = m_of(l, n)
        if c != m + 2:
            continue
        total += 1
        form = classify(l, n, m)
        if form:
            counts[form] += 1
        else:
            counts["UNCLASSIFIED"] += 1
            sig = signature(l, n)
            sigs[sig] += 1
            examples.setdefault(sig, (n, m, digits(l, n)))
    print(f"\n===== l={l}, N={max(comp)} =====")
    print(f"total m+2: {total}")
    for k, v in counts.most_common():
        print(f"  {k}: {v}")
    if counts["UNCLASSIFIED"]:
        print("top misses:")
        for sig, cnt in sigs.most_common(20):
            n, m, d = examples[sig]
            print(f"  {sig}: {cnt}; example n={n}, m={m}, digits={d}")
    else:
        print("  ALL CLASSIFIED")


if __name__ == "__main__":
    for l in [3, 4, 5, 6]:
        verify(l, f"data/dumps/fast_l{l}.txt")
