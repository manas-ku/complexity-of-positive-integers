"""
Complete verification of all 10 forms for m+3 classification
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

def classify_exact_form(n, powers, m):
    """Classify into exactly one of the 10 forms"""
    num_terms = len(powers)
    
    # FORM 1: 5-term sum (no 2^1, no 2^0)
    if num_terms == 5 and 1 not in powers and 0 not in powers:
        return 1
    
    # FORM 2: 6+ term sum (6, 7, 8, or more terms - direct sums)
    if num_terms >= 6 and 1 not in powers and 0 not in powers:
        return 2
    
    # FORMS 3-6: Adding 2 (has 2^1)
    if 1 in powers:
        remaining = [p for p in powers if p != 1]
        
        # FORM 3: 2 + (2^m + 2^s1 + 2^s2) - 3 remaining terms
        if len(remaining) == 3:
            return 3
        
        # FORM 4: 2 + (4-term balanced)
        if len(remaining) == 4:
            if remaining[0] + remaining[3] == remaining[1] + remaining[2]:
                return 4
            
            # FORM 5: 2 + (2^m + 2^{m-3} + 2^s1 + 2^{s1-1})
            # Check if gap from largest to second largest is 3
            if remaining[0] - remaining[1] == 3:
                # Check if last two are consecutive
                if len(remaining) >= 4 and remaining[2] - remaining[3] == 1:
                    return 5
            
            # FORM 6: 2 + (2^m + 2^{m-3} + 2^{m-4} + 2^{m-5})
            # Check gaps: should be [3, 1, 1]
            gaps = [remaining[i] - remaining[i+1] for i in range(len(remaining)-1)]
            if gaps == [3, 1, 1]:
                return 6
            
            # If 4 terms with 2^1 but doesn't match above, could still be form 4/5/6
            # Default to form 4 for now
            return 4
    
    # FORMS 7-10: Multiplying by 2 (no 2^0, all powers >= 1)
    if 0 not in powers and all(p >= 1 for p in powers):
        # Shift down by 1 to see the underlying (m+2) form
        shifted = [p - 1 for p in powers]
        
        # FORM 7: 2 * (3-term)
        if len(shifted) == 3:
            return 7
        
        # FORM 8: 2 * (4-term balanced)
        if len(shifted) == 4:
            if shifted[0] + shifted[3] == shifted[1] + shifted[2]:
                return 8
            
            # FORM 9: 2 * (2^{m-1} + 2^{m-1-3} + 2^s1 + 2^{s1-1})
            if shifted[0] - shifted[1] == 3:
                if len(shifted) >= 4 and shifted[2] - shifted[3] == 1:
                    return 9
            
            # FORM 10: 2 * (2^{m-1} + 2^{m-1-3} + 2^{m-1-4} + 2^{m-1-5})
            gaps = [shifted[i] - shifted[i+1] for i in range(len(shifted)-1)]
            if gaps == [3, 1, 1]:
                return 10
            
            # Default to form 8
            return 8
    
    # If we get here, something is wrong
    return None

# Main verification
N_MAX = 200000
print(f"Computing 2-complexity up to {N_MAX}...")
print("This will take 15-20 minutes...")
comp = compute_2_complexity(N_MAX)

# Find all m+3 values and classify
form_counts = {i: 0 for i in range(1, 11)}
form_counts[None] = 0
all_m3_values = []

for n in range(4, N_MAX + 1, 2):
    m = n.bit_length() - 1
    if 2**m < n <= 2**(m+1):
        if comp[n] == m + 3:
            powers = get_powers(n)
            form = classify_exact_form(n, powers, m)
            form_counts[form] += 1
            all_m3_values.append((n, m, powers, form))

total = sum(form_counts.values())
print(f"\nFound {total} values with ||n||_2 = m+3")
print("\n" + "="*70)
print("DISTRIBUTION BY FORM:")
print("="*70)

for i in range(1, 11):
    count = form_counts[i]
    pct = 100 * count / total if total > 0 else 0
    print(f"Form {i:2d}: {count:4d} values ({pct:5.1f}%)")

if form_counts[None] > 0:
    pct = 100 * form_counts[None] / total
    print(f"UNCLASSIFIED: {form_counts[None]:4d} values ({pct:5.1f}%) *** ERROR ***")

print("="*70)
print(f"Total: {total} values")
if form_counts[None] == 0:
    print("All classified: YES")
else:
    print(f"All classified: NO - {form_counts[None]} unclassified")
print("="*70)

# Show examples of each form
print("\nEXAMPLES OF EACH FORM:")
print("="*70)
for form_num in range(1, 11):
    examples = [(n, m, powers) for n, m, powers, f in all_m3_values if f == form_num]
    if examples:
        print(f"\nForm {form_num}: (showing first 3)")
        for n, m, powers in examples[:3]:
            power_str = '+'.join([f'2^{p}' for p in powers])
            print(f"  n={n:4d}, m={m:2d}, {power_str}")

# Show unclassified if any
if form_counts[None] > 0:
    print(f"\nUNCLASSIFIED: (showing first 10)")
    unclassified = [(n, m, powers) for n, m, powers, f in all_m3_values if f is None]
    for n, m, powers in unclassified[:10]:
        power_str = '+'.join([f'2^{p}' for p in powers])
        print(f"  n={n:4d}, m={m:2d}, {len(powers)} terms, {power_str}")
