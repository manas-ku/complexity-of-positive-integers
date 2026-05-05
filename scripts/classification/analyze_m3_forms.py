"""
Analyze m+3 values for l=2 to find correct structure
Focus on understanding Form 8 and fixing Forms 7,9,10
"""

def compute_2_complexity(N):
    """Compute 2-complexity for all even numbers up to N"""
    comp = {}
    comp[2] = 1
    
    for n in range(4, N + 1, 2):
        comp[n] = float('inf')
        
        # Try addition
        for a in range(2, n // 2 + 1, 2):
            b = n - a
            if b in comp and a in comp:
                comp[n] = min(comp[n], comp[a] + comp[b])
        
        # Try multiplication
        d = 2
        while d * d <= n:
            if n % d == 0 and d % 2 == 0:
                quotient = n // d
                if quotient % 2 == 0:
                    if d in comp and quotient in comp:
                        comp[n] = min(comp[n], comp[d] + comp[quotient])
            d += 2
    
    return comp


def get_powers(n):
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


def analyze_pattern(values):
    """Analyze a list of (n, m, powers) to find patterns"""
    print(f"\nAnalyzing {len(values)} values:")
    
    # Group by number of terms
    by_terms = {}
    for n, m, powers in values:
        k = len(powers)
        if k not in by_terms:
            by_terms[k] = []
        by_terms[k].append((n, m, powers))
    
    for k in sorted(by_terms.keys()):
        print(f"\n  {k}-term sums: {len(by_terms[k])} values")
        # Show first 5 examples
        for n, m, powers in by_terms[k][:5]:
            power_str = '+'.join([f'2^{p}' for p in powers])
            print(f"    n={n:5d}, m={m:2d}, {power_str}")
            
            # Check for patterns
            if k == 4:
                # Check balancing
                if powers[0] + powers[3] == powers[1] + powers[2]:
                    print(f"      -> BALANCED: {powers[0]}+{powers[3]} = {powers[1]}+{powers[2]}")
                # Check gaps
                gaps = [powers[i] - powers[i+1] for i in range(k-1)]
                print(f"      -> Gaps: {gaps}")
                # Check if it's 2 * something
                if all(p >= 1 for p in powers):
                    shifted = [p-1 for p in powers]
                    print(f"      -> Shifted: {shifted}")


print("="*70)
print("ANALYZING m+3 FORMS FOR l=2")
print("="*70)

N = 5000  # Smaller N for quick analysis
print(f"\nComputing 2-complexity up to N={N}...")
comp = compute_2_complexity(N)

# Collect all m+3 values
m3_values = []
for n in range(4, N + 1, 2):
    m = n.bit_length() - 1
    if 2**m < n <= 2**(m+1):
        if comp[n] == m + 3:
            powers = get_powers(n)
            m3_values.append((n, m, powers))

print(f"\nFound {len(m3_values)} values with ||n||_2 = m+3")

# Categorize by current classification logic
forms = {i: [] for i in range(1, 11)}
forms[None] = []

for n, m, powers in m3_values:
    num_terms = len(powers)
    
    # FORM 1: 5-term sum (no 2^1, no 2^0)
    if num_terms == 5 and 1 not in powers and 0 not in powers:
        forms[1].append((n, m, powers))
    # FORM 2: 6+ term sum
    elif num_terms >= 6 and 1 not in powers and 0 not in powers:
        forms[2].append((n, m, powers))
    # FORMS 3-6: Adding 2 (has 2^1)
    elif 1 in powers:
        remaining = [p for p in powers if p != 1]
        if len(remaining) == 3:
            forms[3].append((n, m, powers))
        elif len(remaining) == 4:
            # Try to classify as 4, 5, or 6
            if remaining[0] + remaining[3] == remaining[1] + remaining[2]:
                forms[4].append((n, m, powers))
            elif remaining[0] - remaining[1] == 3 and remaining[2] - remaining[3] == 1:
                forms[5].append((n, m, powers))
            else:
                gaps = [remaining[i] - remaining[i+1] for i in range(len(remaining)-1)]
                if gaps == [3, 1, 1]:
                    forms[6].append((n, m, powers))
                else:
                    forms[4].append((n, m, powers))  # Default
    # FORMS 7-10: Multiplying by 2 (no 2^0, all powers >= 1)
    elif 0 not in powers and all(p >= 1 for p in powers):
        shifted = [p - 1 for p in powers]
        if len(shifted) == 3:
            forms[7].append((n, m, powers))
        elif len(shifted) == 4:
            if shifted[0] + shifted[3] == shifted[1] + shifted[2]:
                forms[8].append((n, m, powers))
            elif shifted[0] - shifted[1] == 3 and shifted[2] - shifted[3] == 1:
                forms[9].append((n, m, powers))
            else:
                gaps = [shifted[i] - shifted[i+1] for i in range(len(shifted)-1)]
                if gaps == [3, 1, 1]:
                    forms[10].append((n, m, powers))
                else:
                    forms[8].append((n, m, powers))  # Default
    else:
        forms[None].append((n, m, powers))

# Print distribution
print("\n" + "="*70)
print("DISTRIBUTION BY FORM:")
print("="*70)
total = len(m3_values)
for i in range(1, 11):
    count = len(forms[i])
    pct = 100 * count / total if total > 0 else 0
    print(f"Form {i:2d}: {count:4d} values ({pct:5.1f}%)")
if forms[None]:
    print(f"UNCLASSIFIED: {len(forms[None])} values")

# Analyze each problematic form
print("\n" + "="*70)
print("DETAILED ANALYSIS OF PROBLEMATIC FORMS:")
print("="*70)

for form_num in [7, 8, 9, 10]:
    if forms[form_num]:
        print(f"\n{'='*70}")
        print(f"FORM {form_num}:")
        print(f"{'='*70}")
        analyze_pattern(forms[form_num])
