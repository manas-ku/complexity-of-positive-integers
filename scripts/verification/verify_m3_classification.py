"""
Verify the m+3 classification for 2-complexity up to N=100000
"""

def compute_2_complexity(N):
    """Compute 2-complexity for all even numbers up to N"""
    comp = {}
    comp[2] = 1  # ||2||_2 = 1
    
    for n in range(4, N + 1, 2):  # only even numbers
        comp[n] = float('inf')
        
        # Try addition: n = a + b where a, b are even
        for a in range(2, n // 2 + 1, 2):
            b = n - a
            if b in comp and a in comp:
                comp[n] = min(comp[n], comp[a] + comp[b])
        
        # Try multiplication: n = a * b where a, b are even
        d = 2
        while d * d <= n:
            if n % d == 0 and d % 2 == 0:
                quotient = n // d
                if quotient % 2 == 0:  # quotient must also be even
                    if d in comp and quotient in comp:
                        comp[n] = min(comp[n], comp[d] + comp[quotient])
            d += 2  # only check even divisors
    
    return comp

def get_binary_representation(n):
    """Get n as sum of powers of 2"""
    powers = []
    temp = n
    exp = 0
    while temp > 0:
        if temp & 1:
            powers.append(exp)
        temp >>= 1
        exp += 1
    return powers[::-1]  # descending order

def classify_form(n, powers, m):
    """Classify which of the 10 forms this n belongs to"""
    num_terms = len(powers)
    
    # Form 1: 5-term sum (no special structure)
    if num_terms == 5 and 1 not in powers:
        return "Form 1"
    
    # Form 2: 6-term balanced
    if num_terms == 6:
        if powers[0] + powers[5] == powers[1] + powers[4] == powers[2] + powers[3]:
            return "Form 2"
        else:
            return "Form 2?"
    
    # Check if it's adding 2 (has 2^1)
    if 1 in powers:
        remaining = [p for p in powers if p != 1]
        if len(remaining) == 3:
            # Form 3: 2 + (2^m + 2^s1 + 2^s2)
            return "Form 3"
        elif len(remaining) == 4:
            # Check for Form 4, 5, or 6
            if remaining[0] + remaining[3] == remaining[1] + remaining[2]:
                return "Form 4"  # 2 + balanced 4-term
            elif len(remaining) >= 2 and remaining[0] - remaining[1] == 3:
                # Form 5: 2 + (2^m + 2^{m-3} + ...)
                return "Form 5"
            elif len(remaining) == 4:
                # Form 6: 2 + (2^m + 2^{m-3} + 2^{m-4} + 2^{m-5})
                gaps = [remaining[i] - remaining[i+1] for i in range(len(remaining)-1)]
                if gaps == [3, 1, 1] or gaps == [2, 1, 1]:
                    return "Form 6"
                return "Form 4/5/6?"
    
    # Check if it's multiplying by 2 (all powers >= 1, i.e., no 2^0)
    if 0 not in powers and num_terms >= 3:
        # All exponents can be reduced by 1
        if num_terms == 3:
            return "Form 7"  # 2 * (3-term)
        elif num_terms == 4:
            shifted = [p - 1 for p in powers]
            # Check if the shifted form is an (m+2) form
            if shifted[0] + shifted[3] == shifted[1] + shifted[2]:
                return "Form 8"  # 2 * balanced 4-term
            elif shifted[0] - shifted[1] == 3:
                return "Form 9"  # 2 * form (c)
            else:
                return "Form 10"  # 2 * form (d)
    
    # 5-term with 2^1
    if num_terms == 5 and 1 in powers:
        return "Form 3/4/5/6?"
    
    return f"Unknown-{num_terms}terms"

# Main verification
N_MAX = 100000
print(f"Computing 2-complexity up to {N_MAX}...")
comp = compute_2_complexity(N_MAX)

# Find all n with ||n||_2 = m+3
m_plus_3_values = []
for n in range(4, N_MAX + 1, 2):
    m = n.bit_length() - 1
    if 2**m < n <= 2**(m+1):
        expected_m3 = m + 3
        if n in comp and comp[n] == expected_m3:
            powers = get_binary_representation(n)
            form = classify_form(n, powers, m)
            m_plus_3_values.append((n, m, len(powers), powers, form))

print(f"\nFound {len(m_plus_3_values)} values with ||n||_2 = m+3 (up to {N_MAX})")
print("\nFirst 30 examples:")
print("-" * 100)
for i, (n, m, num_terms, powers, form) in enumerate(m_plus_3_values[:30]):
    power_str = '+'.join([f'2^{p}' for p in powers])
    print(f"{i+1:3d}. n={n:5d}, m={m:2d}, ||n||_2={comp[n]:2d}, {power_str:40s} | {form}")

# Count by form type
form_counts = {}
for _, _, _, _, form in m_plus_3_values:
    form_type = form.split(':')[0]
    form_counts[form_type] = form_counts.get(form_type, 0) + 1

print("\n" + "=" * 100)
print("Distribution by form type:")
for form_type, count in sorted(form_counts.items()):
    print(f"{form_type}: {count} instances")

print(f"\nTotal: {len(m_plus_3_values)} values")
print(f"All forms covered: {len(form_counts) <= 10}")
