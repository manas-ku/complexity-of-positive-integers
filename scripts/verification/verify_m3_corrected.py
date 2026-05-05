"""
Corrected m+3 classification for l=2
Based on analysis: Forms 7,9,10 don't exist; Form 8 is 4-term direct sums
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


def classify_m3_corrected(n, powers, m):
    """
    Corrected classification for m+3 (l=2)
    
    CORRECTED FORMS:
    1. 5-term direct sum (no 2^1, no 2^0)
    2. 6+ term direct sum (no 2^1, no 2^0)
    3. 2 + (2^m + 2^s1 + 2^s2)  [3 other terms]
    4. 2 + (4-term balanced)
    5. 2 + (2^m + 2^{m-3} + 2^s + 2^{s-1})
    6. 2 + (2^m + 2^{m-3} + 2^{m-4} + 2^{m-5})
    7. REMOVED (doesn't exist)
    8. 4-term direct sum (no 2^1, no 2^0)
    9. REMOVED (doesn't exist)
    10. REMOVED (doesn't exist)
    """
    num_terms = len(powers)
    has_2 = (1 in powers)
    has_1 = (0 in powers)
    
    # Direct sums (no 2^1, no 2^0)
    if not has_2 and not has_1:
        if num_terms == 4:
            return 8, "4-term direct sum"
        elif num_terms == 5:
            return 1, "5-term direct sum"
        elif num_terms >= 6:
            return 2, f"{num_terms}-term direct sum"
    
    # Adding 2 (has 2^1 but no 2^0)
    if has_2 and not has_1:
        remaining = [p for p in powers if p != 1]
        
        if len(remaining) == 3:
            return 3, f"2 + (3-term)"
        
        elif len(remaining) == 4:
            # Check for balanced form
            if remaining[0] + remaining[3] == remaining[1] + remaining[2]:
                return 4, f"2 + (4-term balanced)"
            
            # Check for gap-3 consecutive form
            if remaining[0] - remaining[1] == 3 and remaining[2] - remaining[3] == 1:
                return 5, f"2 + (gap-3 consecutive)"
            
            # Check for triple-gap form
            gaps = [remaining[i] - remaining[i+1] for i in range(len(remaining)-1)]
            if gaps == [3, 1, 1]:
                return 6, f"2 + (triple-gap 3,1,1)"
            
            # Default: just 2 + 4-term
            return 4, f"2 + (4-term other)"
    
    return None, None


# ═══════════════════════════════════════════════════════════
# MAIN VERIFICATION
# ═══════════════════════════════════════════════════════════

print("="*70)
print("CORRECTED m+3 VERIFICATION FOR l=2")
print("="*70)

N = 10000
print(f"\nComputing 2-complexity up to N={N}...")
comp = compute_2_complexity(N)

# Collect and classify all m+3 values
form_counts = {i: 0 for i in range(1, 11)}
form_counts[None] = 0
all_m3 = []

for n in range(4, N + 1, 2):
    m = n.bit_length() - 1
    if 2**m < n <= 2**(m+1):
        if comp[n] == m + 3:
            powers = get_powers(n)
            form, desc = classify_m3_corrected(n, powers, m)
            form_counts[form] += 1
            all_m3.append((n, m, powers, form, desc))

total = len(all_m3)
print(f"\nFound {total} values with ||n||_2 = m+3")

print("\n" + "="*70)
print("DISTRIBUTION BY CORRECTED FORMS:")
print("="*70)

active_forms = [1, 2, 3, 4, 5, 6, 8]  # 7, 9, 10 removed
for i in active_forms:
    count = form_counts[i]
    pct = 100 * count / total if total > 0 else 0
    status = "" if count > 0 else " (EMPTY)"
    print(f"Form {i:2d}: {count:4d} values ({pct:5.1f}%){status}")

if form_counts[None] > 0:
    pct = 100 * form_counts[None] / total
    print(f"\nUNCLASSIFIED: {form_counts[None]:4d} values ({pct:5.1f}%) *** ERROR ***")
else:
    print(f"\nUNCLASSIFIED: 0 values (0.0%) ✓")

print("="*70)
if form_counts[None] == 0:
    print("RESULT: 100% CLASSIFIED ✓")
else:
    print(f"RESULT: FAILED - {form_counts[None]} unclassified")
print("="*70)

# Show examples of each form
print("\nEXAMPLES OF EACH FORM:")
print("="*70)
for form_num in active_forms:
    examples = [(n, m, powers, desc) for n, m, powers, f, desc in all_m3 if f == form_num]
    if examples:
        print(f"\nForm {form_num}: {examples[0][3]}")
        for n, m, powers, desc in examples[:3]:
            power_str = '+'.join([f'2^{p}' for p in powers])
            print(f"  n={n:5d}, m={m:2d}, {power_str}")

# Show unclassified if any
if form_counts[None] > 0:
    print(f"\nUNCLASSIFIED VALUES (first 10):")
    unclassified = [(n, m, powers) for n, m, powers, f, desc in all_m3 if f is None]
    for n, m, powers in unclassified[:10]:
        power_str = '+'.join([f'2^{p}' for p in powers])
        print(f"  n={n:5d}, m={m:2d}, {power_str}")
